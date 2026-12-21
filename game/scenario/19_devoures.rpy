label devoures_j19:
    $ current_day = 19
    $ day_id = 19
    $ roadmap_set_current("day_devoures_19")
    $ current_period = "Matin"
    $ cafeteria_food_level = "empty"
    scene bg_chambre at adaptive_fullscreen, kd_sensory_focus(6.0,1.3) with dissolve

    "J'ai mal dormi. J'ai soif et mon gobelet est cassé."
    "J'entends deux personnes rire dans le couloir. J'essaie de reconnaître l'une des voix en reposant le gobelet."
    play sound "audio/sfx_door.mp3" volume .24
    "La porte claque avant que j'y arrive."
    "Je prends le sac du bureau et je vais voir Iris."

    scene bg_chambre_iris at adaptive_fullscreen with dissolve
    play music audio.music_friendship_02 fadein 1.4 volume .42 if_changed
    $ showGroup([("iris", "fatigue", .32), ("noam", "inquiet", .68)], instant=True)
    iris fatigue "T'as une gueule affreuse. J'aurais aimé que ça vienne de l'éclairage, mais t'es encore pire avec la porte ouverte."
    noam neutre "On peut fermer la porte si ça t'aide à supporter ma gueule."
    iris fatigue "Non, laisse. Ça fait du bien, un peu d'air. Tu peux mettre la carafe là ? Pas dessous, Noam. Sur la chaise. Si je me penche, j'ai envie de vomir."
    "Je pose la carafe. Elle n'a même pas défait ses lacets."
    noam inquiet "Ça t'a réveillée cette nuit ? Le truc au ventre."
    iris fatigue "Toute la nuit. J'ai réussi à m'endormir quand je me suis dit que j'allais devoir me lever. Ça, mon cerveau sait très bien faire."
    iris colere "Et non, je veux pas que tu demandes à Elen de venir. Elle était là à six heures avec un bol vide, elle savait plus quoi mettre dedans. Ça lui a fait du mal de me voir et j'ai pas su quoi lui dire."
    noam inquiet "Je peux lui dire que tu dors."
    iris fatigue "Tu peux lui dire que je suis de mauvaise humeur. Elle te croira plus facilement."
    $ close_up("iris", z=1.62)
    iris fatigue "Tu peux rester encore deux minutes, toi. Seulement si t'as rien à faire. Et arrête de regarder mes mains comme ça, il fait froid."
    noam inquiet "T'as eu une réponse pour l'infirmerie ?"
    iris agace "Non. Sael est passée et elle m'a dit qu'elle allait demander de l'aide aussi. J'ai trois personnes qui demandent de l'aide pour moi, apparemment, et j'ai toujours aussi mal."
    if devoures_j18_iris_help:
        iris fatigue "Je lui ai parlé du vertige d'hier. Je sais que t'avais proposé de lui en parler, mais elle était déjà là. Ça t'évitera de raconter l'histoire une quatrième fois."
        noam neutre "Tant mieux. Je voulais surtout qu'elle sache que c'est pas juste un mal de ventre."
        iris raison "Je lui ai dit exactement ça. Avec des mots un peu plus simples."

    noam raison "J'aimerais que quelqu'un vérifie ce que t'as. Même si ça vient pas de la nourriture."
    iris fatigue "Moi aussi, Noam. Tu crois que ça m'amuse ?"
    noam inquiet "Non. Je sais pas quoi faire."
    iris fatigue "Arrête de me le demander. Ça fait dix fois que je te réponds rien."
    "Je m'apprête à repartir."
    iris fatigue "Eh ! Je t'ai pas dit de partir."
    noam agace "Mais tu viens de..."
    iris agace "Je t'ai dit d'arrêter de me demander ce que tu pouvais faire. Tu peux être chiant sans me rendre service, c'est dans tes compétences."
    noam neutre "Très bien. Je vais te parler d'un truc dont t'as absolument rien à foutre."
    iris fatigue "Vas-y."
    noam neutre "Lysa a récupéré la tablette de Tomas. J'ai vu combien de fichiers il avait sur le même sujet. Dix-sept."
    iris reflexion "Seulement ?"
    noam surpris "Tu fais pareil ?"
    iris fatigue "Non. Je leur donne des noms différents. J'en ai un qui s'appelle « celui que j'utilise », mais je sais plus lequel c'est."
    noam sourire "Et t'en as combien ?"
    iris neutre "J'en sais rien. C'est pour ça que ça m'énerve quand quelqu'un veut ranger mes trucs."
    noam sourire "Juliette écrit « important » au début des messages. Tout est important. Quand elle m'envoie une liste de courses, elle met un point d'exclamation."
    iris sourire "T'oublies souvent ses courses ?"
    noam agace "C'est pas la question."
    iris fatigue "Ça y ressemble."
    noam neutre "Une fois. Enfin, plusieurs fois, mais une seule fois j'avais oublié la seule chose pour laquelle elle m'avait envoyé au magasin."
    iris reflexion "C'était quoi ?"
    noam fatigue "Je m'en rappelle plus."
    iris sourire "Ah, elle doit être heureuse avec toi."
    "Je souris. Elle a fermé les yeux ; j'attends un peu avant de reprendre."
    noam inquiet "Tu voudrais qu'on lui envoie un message ? À quelqu'un de chez toi, je veux dire."
    iris fatigue "J'aimerais bien. Mais si Kami accepte de transmettre un message, le premier que je veux envoyer, c'est pas un mot aux gens qui m'attendent. Je veux un appel à quelqu'un qui puisse venir ici."
    noam raison "Je vais revoir Nyra."
    iris agace "Et je t'interdis de leur dire que j'ai demandé à faire mes adieux."
    noam inquiet "Je comptais pas..."
    iris fatigue "Je sais. Je préfère te prévenir."
    "Je prends une des deux couvertures pliées au pied du lit. Il n'y a presque plus de place sur la chaise."
    if devoures_provisions > 0:
        if devoures_provisions == 1:
            "Il reste un sachet au fond. Le bruit du plastique suffit pour qu'Iris ouvre les yeux."
        else:
            "Je vide les [devoures_provisions] sachets sur le bureau. Un d'eux glisse sous la carafe ; Iris me le montre sans bouger la tête."
        menu:
            "Proposer les derniers sachets à Iris et à ceux qui en ont besoin.":
                noam raison "J'ai gardé ça de l'autre jour. Dis-moi si tu veux en goûter un, n'importe lequel. Le reste, je l'emmène à la cafétéria. J'en peux plus de les compter tous les matins."
                iris fatigue "Laisse-m'en un fermé. Pas le truc que t'as mis près de la carafe, il est mou. Ça, à gauche. Merci. J'ai dit merci, pas la peine de recommencer à me regarder."
                $ devoures_provisions -= 1
                if devoures_provisions > 0:
                    "Je donne les derniers à Sael en sortant. Elle les ouvre devant Ryn ; ils partagent avec les gens qui attendent près de la cuisine."
            "Garder les derniers sachets pour moi.":
                "Je replie les sachets dans le sac. Iris détourne la tête pour essayer de boire, et je pourrais lui en parler à ce moment-là. Je ne le fais pas."
                "Plus tard, je mange les derniers au cours de la journée, par petits bouts, dans ma chambre. Je garde les emballages sur le bureau jusqu'au soir, sans savoir pourquoi."
        $ devoures_provisions = 0
    else:
        "Il n'y a que des miettes dans le sac. Je me demande pourquoi je l'ai pris. Iris me voit le poser, mais elle ne demande rien."
        iris fatigue "On peut se dire qu'on en reparle demain ? J'ai envie de fermer les yeux cinq minutes sans avoir besoin de répondre à quelqu'un."
    "Je reste le temps qu'elle essaie une gorgée. Elle me fait signe de sortir quand elle voit que je ne sais plus où mettre mes mains."
    $ hideGroup()
    stop music fadeout .8

    scene bg_maintenance at adaptive_fullscreen with dissolve
    $ showGroup([("elias","fatigue",.22),("kael","neutre",.50),("noam","fatigue",.78)], instant=True)
    "Je suis passé à l'atelier dans l'espoir qu'Elias ait trouvé un moyen de contacter quelqu'un."
    elias agace "Si tu viens pour la manette, elle est finie. Si tu viens pour autre chose, ça dépend."
    kael sourire "Il est de très mauvaise humeur parce que je lui ai dit qu'elle était plus moche qu'avant."
    elias colere "Tu m'as rendu un tas de plastique ! Un tas ! Je suis désolé de ne pas l'avoir emballé avec un ruban !"
    noam neutre "En fait, je venais pour Iris."
    kael inquiet "Ça va pas ?"
    noam fatigue "Non. Je voudrais savoir s'il y a un appareil ici qui permette de parler à quelqu'un en dehors du Conclave, sans passer par la messagerie de Kami."
    elias reflexion "On peut parler d'une pièce à l'autre avec le réseau local. Pour parler dehors, il faut passer par un relais, et j'ai pas accès au service qui gère ça."
    kael raison "Même dans la salle d'observation ?"
    elias raison "On peut recevoir des données. Je peux pas promettre qu'on peut envoyer un message dans l'autre sens. Et si j'avais un appareil qui le faisait, je saurais pas quel interlocuteur est joignable."
    $ close_up("noam")
    noam colere "Mais on est dans une station orbitale. Y a forcément des gens censés répondre si elle tombe en panne !"
    elias agace "Je te dis pas qu'il n'y en a pas. Je te dis que je sais pas les joindre !"
    "Je me tais. Elias évite mon regard."
    kael reflexion "On pourrait au moins essayer les fonctions d'urgence."
    elias raison "J'ai déjà essayé avec Nyra hier. Ça redirige vers le même formulaire."
    noam fatigue "Elle m'a pas dit ça."
    elias fatigue "Parce qu'on n'a rien trouvé. Je suppose qu'elle a pas envie de te le répéter trois fois."
    kael neutre "T'as demandé à Goumi ?"
    noam agace "Il nous répond qu'il a enregistré la demande."
    kael fatigue "D'accord."
    elias raison "Je veux bien regarder encore. J'ai pas dit que j'arrêtais, Noam. Mais faut pas venir me chercher toutes les vingt minutes. J'ai besoin de savoir ce que j'ai déjà essayé."
    noam fatigue "Ouais. Pardon."
    elias agace "Et maintenant, tu peux me dire pourquoi t'as posé ta main exactement à l'endroit où il y a un truc qui vient de chauffer ?"
    noam surpris "Putain !"
    $ punch_in()
    play sound "audio/sfx_metal_clank.mp3" volume .18
    kael surpris "C'est chaud ?"
    noam agace "Touche pas !"
    elias colere "Mais c'est pas possible, vous êtes deux !"
    kael sourire "Il y avait pas de panneau."
    elias agace "Je vais vous faire un panneau. « Ne pas entrer. » Ce sera plus simple."
    $ hideGroup()
    $ current_period = "Après-midi"
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    play music audio.music_suspicion fadein 1.0 volume .42 if_changed
    $ showGroup([("noam", "fatigue"), ("mara", "inquiet"), ("ryn", "colere"), ("sael", "raison"), ("elen", "fatigue"), ("nyra", "raison"), ("lysa", "neutre")], instant=True)
    "Je suis encore dans l'encadrement quand je comprends qu'on se dispute à propos d'une casserole. Mara la tient par le manche, et Ryn a les deux mains sur la table."
    ryn colere "Je l'ai vue la ranger sur l'étagère du haut, hier. Aujourd'hui elle est sous ton tablier. Tu veux que je te demande quoi, en fait ?"
    elen fatigue "C'est pas mon tablier. Je l'avais posé là pour pas que le manche cogne contre le bac quand on ferme. Je peux te montrer, ça fait un bruit horrible."
    mara raison "On va pas essayer de reproduire le bruit. Ryn, la casserole est vide. J'ai regardé dedans avant de te la montrer."
    ryn colere "Bah oui, elle est vide maintenant. Quand on nous dit qu'il y a rien à manger, je veux pas entendre quelqu'un passer la soirée à faire la vaisselle derrière la porte."
    lysa neutre "Si quelqu'un avait mangé de la soupe hier soir, tu sentirais la soupe dedans. Là, ça sent le chiffon."
    ryn colere "Tu veux que je sente le chiffon aussi ? Prends-le, on va faire le tour de la pièce avec. Putain, je vous demande juste une fois de pas me prendre pour un con."
    sael raison "Elen a fait de l'eau chaude. Elle m'en a apporté. J'ai bu dans mon bol et j'ai rincé mon bol, c'est peut-être aussi moi que t'as entendue."
    play sound "audio/sfx_metal_clank.mp3" volume .28
    mara raison "Ryn, viens avec moi. On va aller demander à tous ceux qui sont là ce qu'ils ont mangé hier. Puis tu vas me dire en face ce que tu comptes faire quand quelqu'un te dira qu'il a mangé un morceau de pain."
    ryn agace "Ça dépend où il l'a trouvé."
    lysa blase "Dans sa bouche, avec un peu de chance."
    ryn colere "Tu veux pas fermer ta gueule, cinq secondes ?"
    lysa colere "Non. T'as commencé à faire le tour des gens ce matin. T'as frappé à ma porte et t'as pas dit bonjour. Si tu viens me voir demain pour me demander de te montrer mes poches, je t'ouvre pas."
    ryn raison "J'étais venu te demander si t'avais vu quelqu'un près du stockage !"
    lysa raison "Tu m'as demandé si j'avais vu quelqu'un, puis si j'étais sortie pendant la nuit, puis si j'avais dormi. Et tu m'as demandé deux fois si j'étais sûre."
    sael raison "Tu fais vraiment ça, Ryn ?"
    ryn agace "Je pose des questions !"
    mara colere "Bah commence par moi, alors. Et après je vais t'en poser."
    noam raison "Attendez. Si on commence à fouiller les chambres, on va trouver des emballages de ce qu'on a mangé avant la pénurie. Ça prouvera rien."
    ryn colere "Je m'en fous de ce qu'on a mangé avant !"
    noam colere "Alors comment tu vas savoir de quand ils datent ?"
    ryn colere "Je saurai !"
    $ close_up("noam")
    noam colere "Mais tu sauras rien, putain !"
    call reactions([("elen","inquiet"),("sael","inquiet"),("mara","surpris")]) from _call_devoures19_noam_reactions
    "Elen recule. C'est moi qu'elle regarde."
    $ release_cam(t=.16)
    sael raison "Noam, baisse d'un ton."
    noam agace "Je veux pas me faire réveiller demain matin par quelqu'un qui a entendu un bruit dans ma chambre."
    ryn colere "T'as quelque chose à cacher ?"
    call cutin("noam") from _call_devoures19_noam_accuse
    noam colere "Va te faire foutre."
    if devoures_j18_position == "boycott":
        ryn agace "Hier, on était du même côté. Aujourd'hui, parce que je pose une question, tu me traites comme si j'étais ton ennemi."
    elif devoures_j18_position == "liberte":
        ryn agace "Hier, tu parlais de laisser les gens choisir. Ça a pas duré longtemps, maintenant que c'est moi qui pose les questions."
    nyra colere "Tu arrêtes immédiatement, Ryn. Tu veux des informations ? Tu viens me voir et tu me dis exactement ce que tu as vu. Je ne veux plus entendre de questions de ce genre."
    mara agace "Moi, j'ai vu Ryn prendre de l'eau ce matin. Il y a quelque chose de suspect ?"
    ryn agace "Mara, c'est pas drôle."
    mara raison "Je sais."
    sael raison "Elen, tu disais que t'avais fait chauffer de l'eau ? C'était pour qui ?"
    elen inquiet "Pour Iris. Enfin, j'en avais fait pour Iris, et puis elle en a pas voulu. Je l'ai ramenée ici. C'est tout. Je peux vous montrer le bol, si vous voulez."
    lysa raison "Non. Tu vas pas chercher un bol pour lui."
    ryn agace "J'ai pas demandé son bol."
    mara colere "Tu veux quoi, alors ?"
    ryn fatigue "J'en ai marre. J'ai juste envie de bouffer un truc et de dormir."
    nyra raison "Moi aussi. Mais tu vas arrêter de t'en prendre aux autres."
    $ wide_shot(t=.10)
    "Mara pose la casserole. Le fond rebondit une fois sur la table. Ryn se décale par habitude pour que Sael puisse s'asseoir, sans quitter Elen des yeux."
    elen fatigue "C'est ça. C'est ce bruit-là. Je l'avais mise dans le tablier pour plus que ça fasse ça."
    "Elle n'a pas parlé à Ryn. C'est à Mara qu'elle dit ça, et Mara attend trop longtemps avant d'acquiescer."
    elen fatigue "Je peux arrêter de venir ici, si ça vous arrange. De toute façon je fais rien. Je pose des bols."
    noam raison "Non. Tu nous aides. Ça fait du bien, de pas avoir à aller chercher tout seul de quoi boire quand on est au fond de son lit."
    ryn colere "Alors dis-le comme ça, Elen. Je vais pas te reprocher de faire boire quelqu'un. J'en sais rien, moi, de ce que vous faites tous enfermés depuis deux jours."
    nyra raison "Mara, repose le manche. Laisse la casserole là. Si l’un de vous trouve à manger, venez me le montrer. Je viens de recompter des étagères vides, je veux pas y retourner parce que quelqu’un a entendu de la vaisselle."
    ryn colere "Et si c'est toi qui en trouves ? On vient te voir avec ton prénom ?"
    call cutin("nyra") from _call_devoures19_nyra_rule
    nyra colere "Oui. S'il y a un endroit où je planque à manger, tu me le montres devant tout le monde. Tu me laisses pas partir dormir en pensant que t'as réglé le problème parce que tu m'as insultée."
    "Elen ne dit plus rien."
    mara fatigue "Est-ce qu'on peut sortir d'ici ? J'arrête pas d'ouvrir la bouche comme si j'allais demander un verre. J'ai de l'eau dans ma chambre. Je sais même pas pourquoi je reste assise devant ces trucs."
    lysa fatigue "Parce que dans ta chambre personne ne t'empêche d'y penser."
    "Ryn ouvre la bouche. Il se frotte les yeux à la place."
    ryn fatigue "Le vingt et un au matin. On va ouvrir le frigo et vous allez m'entendre dire pardon à la casserole. Ça vous va ?"
    elen fatigue "Pas à la casserole. À moi, ce serait bien."
    ryn fatigue "D'accord. À toi."
    "Ryn n'ajoute rien."
    mara agace "Non. Je vais pas attendre que tu me fasses des excuses demain si tu recommences ce soir."
    ryn agace "J'ai dit d'accord."
    mara raison "Non, t'as dit que tu t'excuserais devant le frigo. Je veux pas que tu m'expliques que j'ai le droit de te trouver chiant seulement quand on aura à manger."
    ryn colere "T'as envie de te battre, c'est ça ?"
    mara colere "Tu me casses les couilles !"
    $ close_up("nyra")
    nyra colere "DEHORS. Tous les deux."
    mara surpris "Moi aussi ?"
    nyra raison "Tu as parfaitement entendu. Vous reviendrez quand vous aurez autre chose à faire que vous menacer."
    $ release_cam(t=.16)
    $ showGroup([("noam","fatigue"),("sael","raison"),("elen","fatigue"),("nyra","raison"),("lysa","neutre")], instant=True)
    "Ils sortent sans s'adresser un mot."
    elen fatigue "Je sais plus quoi leur dire. Mara, elle est gentille avec moi d'habitude. Et Ryn aussi, quand il est pas..."
    lysa blase "Quand il est pas Ryn."
    sael raison "Lysa."
    lysa colere "Quoi ? Je vais pas lui inventer des qualités juste parce qu'il est parti."
    elen fatigue "Je voulais pas que vous vous engueuliez à cause de moi."
    noam raison "C'est pas à cause de toi. On a commencé avant même que tu sois là."
    nyra raison "Elen, tu viens me voir si Ryn te redemande quoi que ce soit. Tu ne lui dois pas une inspection de tes affaires."
    sael fatigue "Tu veux que je t'accompagne pour voir Iris ?"
    elen inquiet "Elle m'a dit qu'elle voulait dormir. J'ai peur de la réveiller. Je vais attendre."
    "Elle ne nous regarde plus."
    noam fatigue "J'ai besoin de prendre l'air. Enfin... de changer de pièce."
    $ hideGroup()

    $ current_period = "Soir"
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    stop music fadeout 1.0
    $ showGroup([("noam", "fatigue", .32), ("lysa", "fatigue", .70)], instant=True)
    "Lysa passe avec une deuxième couverture sous le bras et me la donne pendant qu'elle change sa carafe de main. Elle a plié la couverture sur la longueur, comme si elle allait la faire passer par l'entrebâillement d'une porte."
    noam inquiet "Ça fait longtemps que t'es avec elle ? Je peux venir prendre le relais. Ce matin au moins elle arrivait encore à me disputer."
    lysa fatigue "Elle m'a mise dehors. Elle voulait s'habiller toute seule. Je lui ai dit de ne pas se lever et je crois que j'ai dû ressembler à quelqu'un qu'elle connaît, parce qu'elle a tiré la couverture sur sa tête jusqu'à ce que je sorte."
    noam inquiet "C'est peut-être juste qu'elle en a marre d'avoir des gens qui lui disent comment s'asseoir dans sa propre chambre."
    lysa raison "Moi aussi j'en aurais marre. Je vais quand même lui apporter ça. Il y a quelqu'un qui a dit qu'elle faisait semblant de pas manger pour être servie la première quand ça arrivera. Je m'étais promis de pas lui répondre, et je lui ai répondu. J'ai dit qu'il fallait être vraiment con. J'étais pas plus avancée après."
    noam colere "Qui a dit ça ?"
    $ close_up("lysa", z=1.60)
    lysa raison "Je vais pas te donner un nom pour que tu te charges de la deuxième manche. La carafe d'Iris était pleine ce matin. Elle l'est toujours. Tu veux faire quelque chose d'utile, est-ce que tu peux aller me chercher le petit gobelet, dans la cafétéria ? Celui avec une anse. Il traîne près des autres."
    "Je lui ramène le gobelet. Lysa le prend par l'anse, puis essaie elle-même de lever le poignet comme Iris devrait le faire dans le lit. Elle change de prise."
    lysa fatigue "C'est lourd, une carafe. Je m'étais pas rendu compte jusqu'à ce que j'essaie de lui en verser sans déplacer la chaise. Je lui en laisse un peu ici et je reviens remplir, au lieu de lui laisser tout le poids sur les genoux."
    noam inquiet "Tu veux que je rentre avec toi ?"
    lysa raison "Pas tout de suite. On va être deux dans sa chambre et elle pourra plus regarder nulle part sans tomber sur quelqu'un qui demande si ça va. Je viens te chercher si elle veut te voir."
    "Elle me laisse tenir la porte pendant qu'elle prend les deux choses. Ensuite je rentre chez moi."
    lysa fatigue "Il y a un truc que je voudrais te demander. Quand t'es avec elle, parle pas que de sa santé."
    noam inquiet "Je sais."
    lysa raison "Non, je veux dire vraiment. Hier elle m'a demandé si j'avais fini un truc qu'elle m'avait envoyé. Je savais même plus de quoi elle parlait. Elle a essayé de me l'expliquer, et je lui ai dit de boire."
    noam fatigue "Merde."
    lysa fatigue "Ouais. Elle m'a envoyée chier et elle avait raison."
    noam reflexion "C'était quoi, le truc ?"
    lysa neutre "Un jeu de mots. Il faut retrouver un mot avec six lettres et t'en as trois. Elle était persuadée que j'aurais trouvé. J'ai cherché une demi-heure après être sortie."
    noam reflexion "Tu l'as trouvé ?"
    lysa blase "Non. Je peux pas la regarder en face avant de l'avoir trouvé."
    noam sourire "Donne."
    lysa neutre "« Comme une porte qui laisse passer la lumière. » Six lettres, un V au début et un E à la fin."
    noam reflexion "Vit... vitre ? Ça en fait cinq."
    lysa blase "Bravo, Tomas."
    noam neutre "On peut mettre vitrée."
    lysa raison "Ça marche pas avec le reste."
    noam agace "Tu m'as pas donné le reste !"
    lysa neutre "J'ai oublié. Bon, demain, je te montre. Si tu le trouves, tu lui dis pas que je t'ai demandé."
    noam sourire "Et si je lui dis que j'ai passé une heure à essayer ?"
    lysa blase "Elle te croira. T'as une tête de type qui va y passer une heure."
    noam fatigue "Je vais essayer quand même."
    lysa fatigue "Merci."
    noam inquiet "Tu veux que je vienne te remplacer ce soir ?"
    lysa raison "Je t'écris si j'ai besoin. Rentre chez toi. Si on est tous debout à deux heures du matin, on va finir par s'énerver encore plus."
    $ hideGroup()
    scene bg_chambre at adaptive_fullscreen with dissolve
    "Je pose le sac vide sous le bureau. Quand j'éteins, je vois toujours très bien où il est."
    call devoures_day_end(19) from _call_devoures19_day_end
    jump devoures_j20

# Durée minimale des répliques communes : environ 6m55 (2,5 s/réplique).
