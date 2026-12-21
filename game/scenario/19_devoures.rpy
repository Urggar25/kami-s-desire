# Les Dévorés — J19 : la première possibilité de sortir du silence.
# Quatre temps : Iris, recherche Yanma, fouille exigée, doute sur Iris.
# La nourriture conservée est celle du partage de J18, pas un stock nouveau.
default devoures_j19_yanma_project = False
default devoures_j19_ryn_response = "refus"

label devoures_j19:
    $ current_day = 19
    $ day_id = 19
    $ roadmap_set_current("day_devoures_19")
    $ current_period = "Matin"
    $ cafeteria_food_level = "empty"
    $ devoures_j19_yanma_project = False
    $ devoures_j19_ryn_response = "refus"
    $ scripted_room_current = "chambre"
    scene bg_chambre at adaptive_fullscreen, kd_sensory_focus(6.0,1.3) with dissolve
    "Je me réveille sur le côté, le bras coincé sous l'oreiller. J'ai passé la nuit à changer de position sans trouver celle qui me ferait oublier mon ventre."
    "Sur le bureau, j'ai posé hier soir deux petites parts dans un sachet propre. J'ai même écrit « Iris » dessus, comme si quelqu'un risquait de les confondre avec un banquet."
    if devoures_j18_iris_portions > 0:
        "Je vérifie le sachet. Les deux parts sont toujours là, à peine assez pour couvrir le fond."
    else:
        "Le sachet est vide. J'avais cru qu'on aurait de quoi lui garder quelque chose, mais le dernier partage n'a rien laissé."
    "Je regarde une dernière fois la porte. Hier, Iris m'a demandé de venir avec elle à l'infirmerie si les vertiges continuaient. Je compte bien lui rappeler."
    $ current_scene_active = "_DEV19_IRIS"
    $ conclave_lock = False
    $ dortoir_lock = False
    $ free_time_active = False
    $ exploration_libre_active = False
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_devoures19_exit_chambre
    call CORRIDOR_NAVIGATION("dortoir") from _call_devoures19_walk_iris
    $ current_scene_active = None
    scene bg_chambre_iris at adaptive_fullscreen with dissolve
    $ kd_music_cue(audio.music_friendship_02, fadein=1.2)
    play sound "audio/sfx_knock.mp3" volume .24
    "Je frappe. Iris répond au bout d'un moment. Elle est toujours au lit, mais elle a changé de position depuis hier ; sa couverture est tassée contre le mur."
    $ showGroup([("iris","fatigue",.32),("noam","inquiet",.69)], instant=True)
    iris fatigue "Tu peux entrer. Si c'est pour m'annoncer qu'on a encore décidé de ne pas voter, je te préviens, j'ai déjà donné mon avis."
    noam neutre "J'ai connu des accueils plus chaleureux. Tu tiens un registre des visites, maintenant ?"
    iris agace "Je note surtout les gens qui ouvrent la porte pour demander si je respire. Ça ferait un sacré tableau."
    noam raison "C'est gentil, j'ai pensé à t'apporter à manger plutôt que de te poser la question."
    iris surpris "À manger ? Attends, vous avez retrouvé quelque chose ?"
    if devoures_j18_iris_portions > 0:
        "Je dépose le sachet sur la chaise. Iris se redresse trop vite, s'arrête pour reprendre son souffle, puis le regarde sans le toucher."
        noam neutre "Deux petites rations du partage d'hier. C'est pas grand-chose, mais elles sont pour toi."
        iris reflexion "Deux ? T'as fait comment pour en trouver deux alors qu'on était douze autour de la table ?"
        noam raison "Tomas t'a donné la sienne. Il a insisté. Il pense que tu en as plus besoin que lui pour récupérer."
        iris agace "Évidemment. Et je suppose qu'il t'a dit qu'il avait des réserves."
        noam fatigue "Ouais. Il a dit qu'il pouvait attendre."
        iris fatigue "Ça lui ressemble. Il est capable de dire qu'il a de la réserve même si ses jambes tremblent."
        noam raison "Tu veux que je lui rapporte ?"
        iris surpris "Non ! Enfin... je veux dire, attends. Il a pas mangé hier, du coup ?"
        noam neutre "Il avait sa place, son verre et rien dans l'assiette. Il est resté avec nous. Je lui ai demandé deux fois s'il était sûr."
        iris fatigue "Je vais lui écrire. Il a une façon de rendre les choses gênantes, ce type. Tu lui demandes rien et voilà qu'il t'offre son repas."
        noam sourire "Je peux lui transmettre une plainte officielle."
        iris agace "Commence par le remercier. Après, tu peux lui dire que je le trouve idiot."
        "Elle défait le papier. Je m'attendais à devoir insister pour qu'elle goûte au premier morceau."
        "Elle le mange rapidement, puis le second, avec une concentration qui me fait détourner les yeux vers la tablette posée sur son lit."
        noam neutre "Ça passe ?"
        iris fatigue "Pour l'instant. Je sais, c'est pas une réponse très scientifique. Mais j'avais faim, Noam. Vraiment faim."
        noam sourire "Ça me fait plaisir de te voir manger quelque chose."
        iris agace "Alors regarde-moi finir le papier. C'est passionnant, je t'assure."
        $ devoures_j18_iris_portions = 0
    else:
        "Je lui montre le sachet vide avant qu'elle se fasse une fausse idée."
        noam fatigue "J'avais espéré pouvoir te mettre deux parts de côté. En fait, il restait rien. Tomas a proposé de renoncer à la sienne, mais le partage était déjà fini."
        iris fatigue "Bon. Va pas t'inventer des repas pour me faire plaisir. On aura peut-être quelque chose demain."
        noam inquiet "Le vingt et un, Iris. Pas demain."
        iris agace "Je sais. J'essaie de compter les nuits, ça va un peu plus vite."
    "Elle essaie de remettre le sachet plié sur la chaise. Sa main s'arrête à mi-chemin ; elle attend, le poignet posé sur la couverture."
    noam inquiet "T'as encore eu des vertiges ?"
    iris fatigue "Un peu en me levant. Et j'ai passé une mauvaise nuit. Si tu veux le détail, je peux te faire un tableau avec les heures."
    noam raison "Justement, hier tu m'as demandé de venir avec toi à l'infirmerie si ça recommençait."
    iris fatigue "Oui. Je sais ce que j'ai dit."
    noam neutre "Alors on y va. Je t'aide à marcher, on regarde ce qu'il y a là-bas et on rentre. C'est pas une expédition."
    iris agace "Pas ce matin. J'ai réussi à m'installer sans avoir mal partout. J'ai envie de dormir, pas de me faire déplacer dans un autre lit."
    noam inquiet "Mais on n'en sait rien, de ce que t'as. Ça peut être autre chose que la faim. Même si tu me dis que t'as juste besoin de repos, moi je peux pas le vérifier."
    iris raison "Et tu comptes vérifier quoi ? Tu sais te servir du matériel de l'infirmerie, maintenant ?"
    noam fatigue "Non. Mais on peut au moins regarder s'il y a une procédure, un examen automatique, quelque chose."
    iris agace "J'ai fait une demande. Sael en a fait une. Nyra aussi, à ce qu'elle m'a dit. Si je vais là-bas pour attendre devant le même écran, on aura juste changé de pièce."
    noam raison "On peut demander à Elias de venir regarder les appareils. Il saura peut-être..."
    iris colere "Noam. Arrête. C'est mon ventre, pas un problème de câblage. Je veux pas qu'on fasse entrer toute la station dans ma chambre."
    "J'avale ma réponse. Elle tire un peu sur le drap, suffisamment pour cacher le sachet que je viens d'apporter."
    iris fatigue "Je sais que tu t'inquiètes. J'ai pas besoin que tu me le répètes toutes les trente secondes. Là, je voudrais juste ne pas avoir à me lever."
    noam fatigue "D'accord. Je vais pas te forcer."
    iris neutre "Merci. Tu vois, on progresse."
    noam inquiet "Tu me promets au moins de m'écrire si ça empire ? Pas seulement si t'as besoin d'une bouteille."
    iris agace "Si ça empire, je t'écris. Si je m'endors, en revanche, tu me laisses dormir. Ça, c'est la partie compliquée pour toi."
    noam sourire "Je vais faire de mon mieux. Et je vais remercier Tomas."
    iris fatigue "Fais-le. Mais pas devant tout le monde. Il va vouloir me rendre la politesse en s'excusant d'avoir eu faim."
    noam neutre "Je te reconnais bien, là."
    iris agace "Quelle chance. Moi j'aimerais bien me reconnaître dans autre chose qu'une couverture."
    "Elle s'allonge et ferme les yeux. Je reste encore assez longtemps pour entendre sa respiration ralentir, puis je récupère mon sac."
    iris fatigue "Noam ?"
    noam inquiet "Ouais ?"
    iris neutre "Merci d'être venu. Même quand je t'engueule."
    noam sourire "Ça arrive assez souvent pour que j'aie pris l'habitude."
    iris agace "Sors, maintenant."
    $ hideGroup()
    stop music fadeout .9

    $ current_period = "Matin"
    $ scripted_room_current = "chambre"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_devoures19_exit_iris
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    "Dans le couloir, je relis une ancienne demande d'assistance. « Reçue ». « En cours de traitement ». Les mêmes deux phrases sur toutes les lignes."
    "Je pourrais encore aller voir Nyra. Elle me dirait qu'elle relance Kami, et moi je lui demanderais de relancer une fois de plus."
    "Il existe forcément un moyen de demander de l'aide sans passer par elle. La radio me vient tout de suite à l'esprit, puis le règlement : prendre contact avec l'extérieur est interdit."
    "J'efface le message que j'étais en train de rédiger. Elias connaît la station mieux que moi. Et Kael est le genre de type qui démonte un objet juste parce qu'il se demande pourquoi il n'est pas déjà en morceaux."
    $ current_scene_active = "_DEV19_MAINTENANCE"
    call CORRIDOR_NAVIGATION("dortoir") from _call_devoures19_walk_maintenance
    $ current_scene_active = None
    scene bg_maintenance at adaptive_fullscreen with dissolve
    $ kd_music_cue(audio.music_daily_02, fadein=1.2)
    $ showGroup([("elias","fatigue",.18),("kael","reflexion",.49),("noam","neutre",.81)], instant=True)
    "Elias a étalé des boîtiers ouverts sur l'établi. Kael essaie d'en faire tenir deux côte à côte sans laisser les fils se toucher."
    elias agace "Non, pas là. Je viens de te dire que celui-là fonctionne. Si tu le poses sur l'autre, on va encore passer l'après-midi à chercher pourquoi il s'allume plus."
    kael neutre "Je les ai pas branchés, Elias."
    elias fatigue "Je sais. Je préfère avoir raison avant qu'il soit trop tard."
    noam sourire "Je peux repasser quand vous aurez terminé de vous engueuler ?"
    kael sourire "Ça dépend. Tu comptes revenir cette semaine ?"
    elias agace "Entrez, maintenant. J'ai plus assez de salive pour vous faire peur."
    noam neutre "C'est au sujet d'Iris. Enfin, pas directement. Je voulais vous demander quelque chose."
    kael inquiet "Ça va toujours pas ?"
    noam fatigue "Elle dit qu'elle a besoin de repos, elle veut pas aller à l'infirmerie. Je lui ai apporté ses deux parts ce matin et elle a réussi à manger, mais..."
    elias raison "Deux parts ?"
    noam raison "Tomas a laissé la sienne hier soir. Je lui ai gardé ce qui était prévu."
    elias fatigue "Ah. D'accord. Je demanderai à Tomas comment il tient debout. Qu'est-ce qu'on peut faire pour toi ?"
    noam reflexion "On a des appareils de communication ici. Mais chaque fois qu'on essaie de demander de l'aide, on retombe sur Kami. Est-ce qu'il existe un moyen d'envoyer un message dehors autrement ?"
    elias reflexion "Tu me poses une question ou tu me demandes d'enfreindre le règlement ? Parce que je voudrais savoir de quoi je suis accusé avant de répondre."
    noam fatigue "Je te demande ce qui est techniquement possible. Après, on verra."
    kael neutre "Il parle de la radio, j'imagine."
    noam raison "Justement, la radio est interdite. Je pensais qu'il devait exister autre chose."
    elias raison "Le règlement interdit d'initier un contact avec l'extérieur. Ce n'est pas écrit « sauf si vous trouvez un appareil original »."
    noam agace "Je connais le règlement ! Iris n'arrive plus à se lever et personne nous répond. Je voudrais juste savoir si on a un autre moyen."
    "Elias repose un tournevis. Ce n'est pas un grand geste, mais je vois qu'il a arrêté de penser à ses boîtiers."
    elias fatigue "Les communications que je peux tester passent par des relais. Sans accès aux services extérieurs, je peux faire parler deux salles entre elles, pas la Terre avec nous."
    noam inquiet "Et si on faisait passer un message autrement qu'avec une voix ? Une suite de signes, de chiffres, n'importe quoi. Quelque chose que quelqu'un puisse comprendre."
    kael reflexion "Attends. Autrement qu'avec une voix..."
    "Il cherche sa tablette entre les boîtiers, la trouve sous une feuille de plastique et fait défiler une vieille note."
    kael raison "Ça me rappelle un truc. Les ondes Yanma. J'avais lu un article sur un système qui utilisait des impulsions codées pour transmettre des informations très loin, dans l'espace."
    noam surpris "Les quoi ?"
    elias reflexion "Yanma ? J'ai déjà vu le nom. Pas sur nos équipements, sur une référence de maintenance. Mais je me souviens plus de quoi ça parlait."
    kael neutre "C'est pas une radio pour discuter. Tu n'envoies pas une conversation. Tu envoies un signal, un code, et la personne à l'autre bout doit pouvoir le reconnaître et le décoder."
    noam raison "Donc on pourrait envoyer « on a besoin d'aide » ?"
    kael reflexion "En théorie, oui. Mais il faut déjà savoir sous quelle forme l'envoyer. Et il faut quelqu'un pour écouter. C'est pas parce qu'on arrive à produire un signal que la Terre va se précipiter ici."
    elias raison "Et il te faut un émetteur. Je regarde cet atelier depuis des jours, j'ai pas vu un appareil avec « Yanma » écrit dessus."
    kael sourire "Tu serais déçu s'il y avait une étiquette aussi pratique."
    elias agace "Je serais surtout très content de pas devoir démonter tous les tiroirs."
    noam neutre "T'en as déjà utilisé un, Kael ?"
    kael fatigue "Non. Jamais. J'ai lu des trucs dessus et je trouvais ça plutôt élégant, sur le papier. Dans la vraie vie, j'imagine qu'on passe surtout beaucoup de temps à régler des choses qui marchent pas."
    noam reflexion "Et on peut en fabriquer un ? Avec ce qu'il y a ici ?"
    kael reflexion "J'en sais rien. On pourrait peut-être essayer de reproduire un émetteur très simple, mais je dois retrouver comment ça fonctionne. Là, je te parle de mémoire et ça date."
    elias raison "Si vous voulez savoir si on a les pièces, il faut d'abord une liste. Je vais pas commencer à arracher des modules d'une console de sécurité parce que Kael se souvient vaguement d'un schéma."
    kael neutre "J'ai pas dit qu'on allait arracher quoi que ce soit."
    elias neutre "C'est ce que tu dis toujours au début."
    "Je regarde leurs deux boîtiers. Ils sont presque identiques. Elias a dessiné un petit trait noir sur celui qui fonctionne."
    noam inquiet "Si c'était faisable... il faudrait combien de temps ?"
    kael raison "T'as pas entendu ? J'ai même pas le schéma. Laisse-moi une journée pour comprendre si ça vaut le coup de chercher des pièces."
    noam fatigue "Une journée, je peux attendre. Enfin, ça dépend pour qui."
    kael inquiet "Je sais. Pour Iris. Je vais regarder, Noam. Mais je te promets pas un miracle."
    elias reflexion "Il y a encore un problème. Si on met vraiment en marche ce genre d'appareil, on risque de brouiller quelque chose qu'on ne connaît pas. Les communications de la station, les instruments, j'en sais rien."
    kael raison "Justement. On ne branche rien avant d'avoir compris la fréquence, ou ce qui en tient lieu. Et on teste sans émettre vers l'extérieur."
    noam reflexion "Tu sais au moins qui pourrait t'aider à trouver des informations ?"
    kael neutre "Tomas. Il est beaucoup plus calé que moi sur les systèmes qu'on utilisait dans les anciennes installations orbitales. Et si je me trompe de technologie, il se fera un plaisir de me le dire."
    elias sourire "Ça, on peut lui faire confiance."
    noam sourire "J'aurais pas cru être content que Tomas vienne nous expliquer pendant une heure pourquoi on a tort."
    kael neutre "Lui non plus, je pense."
    elias reflexion "Avant de lui en parler, mettez-vous d'accord sur ce que vous voulez faire. Un appel de détresse, c'est toujours un contact vers l'extérieur. Si Kami l'apprend, elle pourra vous opposer le règlement."
    noam raison "On n'a encore rien envoyé. On cherche juste si ça existe. Et si quelqu'un peut intervenir pour Iris, je veux au moins pouvoir envisager de le prévenir."
    kael fatigue "On peut chercher. Mais je vais pas construire un truc dangereux dans ton dos. D'abord le schéma, ensuite on discute tous les trois."
    noam neutre "D'accord. Je te laisse travailler."
    kael raison "Attends, il y a une chose. Si tu vas voir Iris, ne lui dis pas qu'on a trouvé une solution. On a trouvé un nom. C'est tout."
    noam fatigue "Ouais. Je sais. J'avais presque commencé à y croire."
    elias neutre "Tu peux y croire un peu, c'est pas interdit. C'est l'étape d'après qui l'est."
    "Kael recommence à déplacer ses boîtiers. Cette fois, Elias ne lui dit rien jusqu'au moment où il prend le mauvais."
    elias colere "L'AUTRE, Kael ! J'ai mis une marque dessus !"
    kael surpris "Ah. J'avais cru que c'était une rayure."
    noam sourire "Bonne chance pour les ondes."
    $ devoures_j19_yanma_project = True
    $ unlock_codex_page("ondes_yanma")
    $ hideGroup()
    stop music fadeout .7

    $ current_period = "Après-midi"
    "Je passe une bonne partie du retour à essayer de retrouver le mot que Kael a employé. Yanma. Je le tape sur ma tablette pour ne pas l'oublier, puis je range l'appareil."
    "J'ai envie de boire. Je n'ai pas envie de retourner à la cafétéria. Je décide de passer chez moi."
    $ current_scene_active = "_DEV19_DORTOIR"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_maintenance") from _call_devoures19_exit_maintenance
    call CORRIDOR_NAVIGATION("maintenance") from _call_devoures19_walk_dortoir
    $ current_scene_active = None
    scene bg_dortoir at adaptive_fullscreen with dissolve
    $ kd_music_cue(audio.music_suspicion, fadein=1.2)
    "Ryn attend près de l'entrée du dortoir. Quand je passe, il recule d'un pas pour me laisser circuler, puis il me suit du regard."
    $ showGroup([("ryn","fatigue",.31),("noam","neutre",.7)], instant=True)
    ryn fatigue "Noam. Tu rentres ?"
    noam neutre "Ouais. Pourquoi ?"
    ryn reflexion "Je voulais te demander un truc. Pas devant les autres. Enfin, je voudrais éviter qu'on recommence à gueuler pour rien."
    noam agace "Ça commence pas très bien."
    ryn raison "Il y a quelques jours, t'avais encore un sac de nourriture. On l'a tous vu, et on sait que t'en as apporté une partie à la cafétéria."
    noam raison "Je l'ai apporté pour que tout le monde en profite. C'est devenu un problème ?"
    ryn fatigue "Non. Attends que j'aie fini. Je dis pas que t'as rien donné."
    noam fatigue "D'accord. Je t'écoute."
    ryn raison "On a vérifié le stockage. Il reste rien. Les deux derniers morceaux ont été distribués hier. Mais moi, je sais pas ce qu'il y avait exactement dans ton sac avant."
    if devoures_reported_provisions:
        noam agace "Nyra a vu le sac. Elen a tout noté. Tu veux que je te fasse signer une copie du carnet ?"
        ryn fatigue "Elles ont noté ce que t'as apporté. Pas forcément ce qui pouvait rester dans ta chambre."
    else:
        noam colere "Tu veux refaire l'interrogatoire de Nyra ? Je lui ai déjà expliqué d'où venait le sac. J'en avais pas des centaines."
        ryn raison "Je te parle pas de la provenance. Je te parle de ce qu'il pourrait en rester."
    ryn raison "Si on regardait juste chez toi, cinq minutes, on serait fixés. Tu nous montres le tiroir, on vérifie qu'il est vide et c'est fini."
    noam surpris "Pardon ?"
    ryn reflexion "J'ai dit « on ». Toi et moi. J'ai pas envie de venir avec une délégation."
    noam colere "Mais t'es complètement malade ? Tu veux entrer dans ma chambre et fouiller mes affaires parce que j'ai fait l'erreur de partager ce que j'avais ?"
    ryn agace "Je te demande la permission ! Justement parce que je veux pas entrer sans toi."
    noam raison "Et je te réponds non."
    ryn fatigue "D'accord. Mais tu peux comprendre pourquoi j'insiste. On n'a plus rien et personne ne sait comment on a pu tout manger aussi vite."
    noam agace "Tu penses vraiment que j'ai un garde-manger derrière mon lit ?"
    ryn raison "Je sais pas. Tu me demandes ce que je pense et c'est ça le problème : je sais plus quoi penser."
    "Il parle moins fort que d'habitude. À plusieurs reprises, il regarde la porte derrière moi, comme s'il attendait qu'un autre représentant arrive."
    ryn fatigue "Si j'avais été le seul à recevoir un sac, tu m'aurais demandé si j'en avais encore ?"
    noam reflexion "Je t'aurais demandé si t'avais de quoi partager. Pas si je pouvais vérifier tes sous-vêtements."
    ryn agace "Je veux pas fouiller tes sous-vêtements ! Je veux voir s'il reste de la bouffe."
    noam raison "Alors pourquoi ça devrait être chez moi ? Pourquoi tu demandes pas à tout le monde ?"
    ryn fatigue "Parce que toi, on sait que t'en avais. Je vais pas faire comme si j'avais vu quelqu'un d'autre avec un sac."
    "Je cherche une réponse, et c'est précisément ce qui m'agace. Je suis en train de me justifier d'avoir apporté à manger."
    menu:
        "Rappeler à Ryn ce que j'ai déjà partagé.":
            $ devoures_j19_ryn_response = "partage"
            noam colere "Je suis venu avec mon propre sac pendant que vous comptiez les miettes du frigo. Si j'avais voulu tout garder, j'aurais pu le faire sans que tu t'en aperçoives. Tu me remercies en me demandant d'ouvrir mes tiroirs ?"
            ryn fatigue "Je t'ai remercié. Je te l'ai dit ce jour-là. Ça change pas le fait que j'ai faim aujourd'hui."
            noam agace "Moi aussi, j'ai faim. On est douze dans cette situation."
        "Lui demander s'il accepterait qu'on fouille chez lui.":
            $ devoures_j19_ryn_response = "intimite"
            noam raison "Très bien. On commence par chez toi, alors. Tu me montres tes placards, tes affaires, sous ton matelas. On pourra même regarder tes messages si ça peut nous rassurer."
            ryn surpris "Mes messages ? Ça n'a rien à voir !"
            noam agace "Alors où tu décides que ça s'arrête ? Parce que moi, j'ai décidé avant la porte."
            ryn fatigue "Je te demande juste de montrer le tiroir où tu gardais le sac."
    ryn raison "Je te force pas. Mais il faut qu'on se mette d'accord sur un moyen de vérifier ce qu'on se raconte."
    noam colere "Pas en fouillant les chambres. Et certainement pas la mienne."
    "Une porte s'ouvre plus loin. Mara sort du dortoir avec une bouteille vide, puis s'immobilise en nous voyant plantés devant l'entrée."
    $ showGroup([("mara","neutre",.17),("ryn","agace",.48),("noam","colere",.8)], instant=True)
    mara neutre "Ça va ? Vous bloquez la porte depuis combien de temps ? J'ai cru qu'il y avait quelqu'un qui réparait le verrou."
    ryn raison "Je demande à Noam s'il lui reste des provisions."
    mara agace "Il reste quelque chose à qui, exactement ?"
    noam colere "Il veut fouiller ma chambre pour être sûr que j'ai pas caché de nourriture."
    mara surpris "Tu veux faire quoi ?"
    ryn fatigue "Vérifier. Avec son accord. Et il m'a dit non."
    mara raison "Ben voilà. Il t'a dit non. J'aimerais bien traverser avant que vous recommenciez."
    "Elle essaie de passer entre nous. Ryn se décale, mais continue de parler par-dessus son épaule."
    ryn agace "On a passé trois jours à nous demander où était passée la nourriture. Maintenant, dès qu'on propose une vérification, c'est une attaque personnelle."
    mara colere "Tu demandes à quelqu'un d'ouvrir ses placards parce que tu le soupçonnes de mentir. C'est quoi, sinon ?"
    ryn raison "Et quand quelqu'un sera vraiment en train de mentir, tu veux qu'on fasse quoi ? Qu'on attende qu'il ait fini de manger ?"
    mara reflexion "T'as pas une preuve. T'as une idée. Et t'as faim. C'est pas la même chose."
    ryn agace "Tu vas m'expliquer comment j'ai faim, maintenant ?"
    mara raison "Non, ça, j'ai remarqué. La moitié du Conclave t'entend depuis le début de la semaine."
    noam fatigue "On vient de rejeter l'ouverture d'ARCHIVE parce qu'on voulait pas exposer les affaires privées de tout le monde. Et là, tu voudrais que j'ouvre ma chambre pour te prouver que j'ai rien ?"
    ryn reflexion "ARCHIVE, c'était des dossiers sur des millions de gens. Là, on parle de nourriture pour douze personnes qui ont faim. Tu trouves vraiment que c'est pareil ?"
    mara raison "C'est pas pareil. Mais ça commence toujours avec quelqu'un qui a une bonne raison de vérifier ce que fait son voisin."
    ryn fatigue "Je sais plus quoi vous dire. Si je me tais, vous dites que je m'en fous. Si j'essaie de comprendre, vous me dites que je suis un malade."
    noam agace "Personne t'a demandé de te taire. Je te demande de me laisser rentrer."
    ryn colere "Alors rentre, putain ! J'ai pas la main sur la porte !"
    $ close_up("noam", t=.14)
    "Je me retourne vers l'entrée. Le badge reste une seconde contre le lecteur avant de biper. Je dois m'y reprendre à deux fois."
    mara fatigue "Ryn. Tu peux être inquiet et arrêter de demander aux gens de te montrer leurs tiroirs. Les deux en même temps."
    ryn fatigue "J'avais compris."
    mara raison "Non. Sinon tu serais pas encore là."
    $ release_cam(t=.16)
    "Ryn passe une main sur son visage. Il ne me suit pas. Je le vois seulement s'éloigner quand Mara se décale pour me laisser entrer."
    ryn fatigue "Si tu retrouves quelque chose, n'attends pas deux jours pour nous le dire."
    noam colere "Va boire un verre, Ryn."
    mara agace "Et toi, arrête. Tu vas pas le convaincre ce soir."
    $ hideGroup()
    stop music fadeout .8

    $ current_period = "Soir"
    scene bg_dortoir at adaptive_fullscreen with dissolve
    "Je suis enfin arrivé devant les chambres. J'ai encore chaud au visage. Je voudrais m'asseoir chez moi et ne parler à personne pendant une heure."
    "Une voix arrive du couloir. J'entends le prénom d'Iris et je ralentis sans vraiment y penser."
    scene bg_dortoir at adaptive_fullscreen with dissolve
    $ showGroup([("sael","fatigue",.33),("lysa","neutre",.7)], instant=True)
    "Sael et Lysa sont à quelques pas, près d'une porte entrouverte. Elles parlent suffisamment bas pour ne pas réveiller quelqu'un ; je reste de l'autre côté du passage."
    sael fatigue "Je suis passée la voir en début d’après-midi. Je lui ai proposé de l'accompagner à l'infirmerie. Encore. Et elle m'a dit qu'elle préférait rester là."
    lysa raison "Elle me l'a dit aussi. Elle est épuisée, Sael. Je pense pas qu'elle fasse ça pour t'embêter."
    sael raison "Je sais bien ! C'est pas ce que je dis. Mais ça fait plusieurs jours qu'elle nous décrit des douleurs et des vertiges. Quand je lui propose qu'on essaie de comprendre, elle refuse."
    lysa neutre "Peut-être qu'elle a peur de ce qu'on pourrait lui trouver. Ou qu'elle a pas envie de passer sa journée sur un lit encore plus froid."
    sael raison "Peut-être. J'aimerais juste qu'elle me le dise. Là, je vais dans sa chambre, j'essaie de pas trop la déranger, et je ressors sans savoir si j'ai servi à quoi que ce soit."
    lysa fatigue "Elle m'a envoyée promener hier parce que je lui demandais de boire. Dix minutes après, elle m'a écrit pour me demander un truc qui avait rien à voir. Ça lui ressemble assez."
    sael neutre "Elle t'a demandé quoi ?"
    lysa blase "Si je savais pourquoi son jeu de mots avait une case en trop. J'ai regardé pendant vingt minutes avant de comprendre qu'elle avait probablement mal recopié la grille."
    sael fatigue "Au moins, vous avez pu parler d'autre chose. Moi, j'ai l'impression que chaque fois que je viens, je lui pose la même question."
    lysa raison "C'est aussi parce qu'on a peur de la voir empirer. Je me suis surprise à compter combien de fois elle se levait, comme si ça allait m'apprendre quelque chose."
    sael inquiet "Lysa... T'as vu les parts qu'on lui a gardées hier ?"
    lysa neutre "Oui. Tomas a donné la sienne. C'était gentil de sa part."
    sael reflexion "Et Iris les a mangées, ce matin ?"
    lysa raison "Noam les lui a apportées. J'ai pas surveillé combien elle a mangé. Pourquoi ?"
    "Sael ne répond pas tout de suite. Je vois sa main remonter jusqu'à son col, puis redescendre."
    sael fatigue "On est tous en train de compter ce qu'on donne, ce qu'on reçoit. Je déteste ça. Aujourd'hui, je me suis entendue demander combien de temps elle avait mis à finir sa part."
    lysa colere "Sael, elle est malade. Si elle a faim, c'est plutôt une bonne nouvelle."
    sael raison "Je sais. Et je voudrais que ce soit aussi simple."
    lysa reflexion "Mais ?"
    sael inquiet "Mais elle refuse de se faire examiner, elle ne veut plus sortir de sa chambre et elle sait que Tomas s'est privé pour elle. Je me suis demandé... enfin, non, laisse."
    lysa colere "Non. Dis ce que t'as à dire."
    sael fatigue "Tu vas me détester."
    lysa raison "Essaie quand même."
    sael inquiet "Est-ce qu'elle pourrait exagérer ce qui lui arrive ? Juste pour qu'on lui donne un peu plus à manger ?"
    stop music fadeout .15
    $ close_up("sael", z=1.58, t=.17)
    pause .4
    $ release_cam(t=.12)
    $ hideGroup()
    scene black with Dissolve(.45)
    call devoures_day_end(19) from _call_devoures19_day_end
    jump devoures_j20

# Le calcul de durée doit porter sur les répliques réellement communes
# après vérification des branches conditionnelles et des choix.
