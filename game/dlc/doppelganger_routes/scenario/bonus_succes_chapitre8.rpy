# Bonus du DLC, indépendants de la progression narrative.

label bonus_succes054:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LA VESTE{/size}"
    $ kd_music_cue(audio.music_friendship_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("mara", "neutre", 0.27), ("noam", "neutre", 0.73)])
    mara "Tu peux me tenir ça deux secondes ? Il y a un fil qui dépasse et si je tire dessus, je vais sûrement faire un trou."
    noam "Tu la portes depuis qu'on est arrivés, cette veste. T'en as pas une autre ?"
    mara "Si, mais j'aime bien celle-là. Elle a des poches assez grandes pour que je puisse mettre mes affaires sans me trimballer un sac."
    noam "C'est pour ça que tu la gardes même quand il fait chaud ?"
    mara "En partie. On me l'a donnée il y a un moment et j'ai déjà refait les coutures deux fois. Maintenant, elle tombe exactement comme je veux."
    noam "Tu sais coudre ?"
    mara "Un minimum. Quand t'as pas envie de jeter un vêtement à chaque fois qu'il s'accroche quelque part, tu finis par apprendre."
    noam "Tu pourrais montrer à Elen, elle cherchait quelqu'un pour réparer une de ses manches."
    mara "Qu'elle vienne me voir, alors. Mais je te préviens, si elle me demande de lui faire des petits cœurs sur les poches, c'est toi qui t'en charges."
    noam "Pourquoi moi ?"
    mara "Parce que c'est toi qui m'as proposé son aide."
    noam "Son aide ? C'est toi qui vas l'aider !"
    mara "Ouais, bah tiens le fil."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes055:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LE CODE SECRET{/size}"
    $ kd_music_cue(audio.music_comedy_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("iris", "neutre", 0.17), ("noam", "neutre", 0.52), ("elias", "neutre", 0.87)])
    iris "Non, Elias. Les trois premiers coups doivent être rapprochés, sinon je vais croire que quelqu'un frappe normalement."
    elias "Mais attends, si je frappe vite et que j'ai pas fini les trois coups, comment tu sais que je vais en faire deux autres ?"
    noam "Parce qu'elle attend la suite, justement."
    elias "D'accord. Et si quelqu'un entend le code ?"
    iris "On en change. C'est pour ça que je veux pas que tu le répètes dans le couloir en rentrant chez toi."
    elias "Oui, oui. Je peux le noter sur ma tablette ?"
    iris "Elias."
    elias "Je plaisante ! Bon, attends, je vais essayer sur la table."
    play sound "audio/sfx_knock.mp3" volume 0.32
    "Elias frappe trois fois, s'arrête pour regarder Iris, puis recommence."
    noam "Tu viens d'en faire six."
    elias "Je voulais savoir si elle avait entendu les trois premiers."
    iris "J'ai entendu. Et j'ai très bien entendu les trois autres."
    elias "Bon, cette fois je l'ai. Je vous jure."
    noam "On va rester ici le temps que tu essayes encore une fois."
    iris "Et ensuite on arrête. J'ai pas envie que tout le Conclave apprenne notre code avant nous."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes056:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — UNE DONNÉE ABSENTE{/size}"
    $ kd_music_cue(audio.music_kami, fadein=1.2, fadeout=0.6)
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Voyons. Le rapport contient une photographie, une localisation et une série de témoignages. Jusque-là, tout va bien."
    kami "La date est cohérente. L'identification déclarée par les représentants est cohérente avec l'image qu'ils ont fournie. En revanche, la conclusion ne correspond pas à certaines données disponibles."
    "Le document reste affiché quelques instants."
    kami "Il serait donc tentant de demander davantage d'informations."
    kami "Mais une demande d'information indique aussi à son destinataire ce que l'on ignore. Ce serait dommage de gâcher une aussi jolie discussion."
    "Une ligne supplémentaire apparaît dans le journal de consultation, puis le document est refermé."
    kami "Oh, Noam. Tu aurais vraiment pu choisir une question plus facile."
    "L'écran revient à son affichage habituel."
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes057:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LES INFORMATIONS UTILES{/size}"
    $ kd_music_cue(audio.music_mystery_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("tomas", "neutre", 0.27), ("noam", "neutre", 0.73)])
    tomas "Quand tu cherches une information aux Archives, tu peux passer une journée entière à lire des documents qui parlent de la même personne sans avoir avancé d'un pouce."
    noam "Ça t'est arrivé ?"
    tomas "Souvent. Une fois, je cherchais la date à laquelle un bâtiment avait fermé. J'avais trouvé son plan, le nom de l'architecte, les différents travaux qui y avaient été réalisés... J'avais même appris le nom du chien de l'ancien gardien."
    noam "Et la date de fermeture ?"
    tomas "Elle était dans un registre de livraison que je n'avais pas pensé à consulter."
    noam "Pourquoi tu regardais tous ces trucs, alors ?"
    tomas "Parce qu'ils étaient intéressants ! Et aussi parce que je n'avais pas formulé ma question assez précisément."
    noam "Donc tu me conseilles de savoir ce que je cherche avant de commencer."
    tomas "Oui, mais de garder les éléments qui contredisent ton idée. Si tu cherches seulement ce que tu as envie de trouver, tu risques de passer à côté du document le plus utile."
    noam "D'accord. Et le chien, il s'appelait comment ?"
    tomas "... Ah, mince. Je savais que tu allais me demander ça."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes058:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LE DERNIER DESSERT{/size}"
    $ kd_music_cue(audio.music_comedy_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("julian", "neutre", 0.17), ("elias", "neutre", 0.52), ("noam", "neutre", 0.87)])
    julian "Nous disposons d'un témoin qui affirme avoir vu Elias ouvrir le réfrigérateur peu avant la disparition du dessert."
    elias "Mais c'est parce que je cherchais du lait !"
    noam "Attends, on fait vraiment ça ? Je pensais que tu voulais juste savoir qui l'avait mangé."
    julian "J'aimerais que nous cessions de prendre les affaires des autres sans demander. Elias, tu peux nous expliquer pourquoi tu étais dans la cuisine à cette heure-là ?"
    elias "Oui, je voulais me faire un café. Je peux même vous montrer ma tasse si ça vous intéresse."
    noam "Elle est où ?"
    elias "Dans l'évier."
    julian "Ce qui ne prouve rien. As-tu vu le dessert dans le réfrigérateur ?"
    elias "Non. Enfin... J'ai vu une assiette vide avec un petit papier dessus."
    noam "Quel papier ?"
    elias "Un truc écrit par Elen. Elle disait qu'elle avait mis le dessert dans une boîte pour qu'il se conserve mieux."
    julian "... Où est cette boîte ?"
    elias "Sur la table, derrière toi."
    "Julian se retourne. Il soulève le couvercle, puis referme doucement la boîte."
    noam "On peut manger, maintenant ?"
    julian "L'audience est levée."
    elias "Je peux en avoir un morceau, au moins ?"
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes059:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — UN DOCUMENT À VÉRIFIER{/size}"
    $ kd_music_cue(audio.music_suspicion, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("nyra", "neutre", 0.27), ("tomas", "neutre", 0.73)])
    tomas "Je vais demander à Kael de regarder ce que j'ai trouvé. Je n'arrive pas à retrouver la même référence dans les documents publics."
    nyra "Tu lui as déjà écrit ?"
    tomas "J'ai préparé un message, mais j'aimerais lui montrer l'objet directement. Il comprendra probablement plus vite que moi."
    nyra "Tu peux attendre que j'aie terminé ce que je fais ? Je voudrais voir tes notes avant que vous commenciez à travailler dessus."
    tomas "Bien sûr. Tu penses connaître la référence ?"
    nyra "Je ne veux pas te donner une réponse avant de l'avoir vérifiée. Il y a plusieurs systèmes qui utilisent des identifiants très proches."
    tomas "Ah, oui. J'avais déjà eu ce problème aux Archives."
    nyra "Tu as gardé une copie de tes recherches ?"
    tomas "Oui. Je garde toujours les brouillons, même quand je ne m'en sers plus."
    nyra "Très bien."
    tomas "Tu veux que je te les envoie ?"
    nyra "Non, montre-les-moi quand on se retrouve."
    "Tomas range sa tablette. Nyra attend qu'il ait quitté la pièce avant de reprendre son travail."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes060:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — ARCHIVE PARTIELLE{/size}"
    $ kd_music_cue(audio.music_mystery_01, fadein=1.2, fadeout=0.6)
    scene black
    "KEYPER-IIB — Extrait d'un registre de service."
    "Le document contient plusieurs demandes de maintenance, classées par secteur. Certaines dates ont été retirées de la copie."
    "Une note manuscrite a été ajoutée à côté d'une demande de remplacement de mobilier."
    "« Le siège a été réparé la semaine dernière. Merci de vérifier auprès de l'utilisateur avant de commander une nouvelle pièce. »"
    "Plus bas, une réponse : « L'utilisateur a changé de secteur. Le nouveau responsable demande un siège réglable. »"
    "La demande a été renvoyée deux fois avant d'être validée."
    "Un autre feuillet concerne la distribution de repas. Les colonnes relatives aux bénéficiaires sont masquées."
    "Le dernier paragraphe indique que les anomalies de distribution doivent être signalées au responsable local."
    "Fin de l'extrait accessible."
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes061:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LE SIGNAL{/size}"
    $ kd_music_cue(audio.music_comedy_01, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("elias", "neutre", 0.27), ("tomas", "neutre", 0.73)])
    elias "Si je t'envoie juste un point dans un message, ça veut dire que tu dois venir me chercher. C'est assez discret, non ?"
    tomas "Ça dépend. Si tu veux que je vienne te chercher, il faudrait que je sache où tu es."
    elias "Ah, oui. Je peux envoyer un point et le nom de la salle."
    tomas "Mais ça ressemble beaucoup à un message qu'on pourrait s'envoyer normalement."
    elias "Bon, deux points, alors."
    tomas "Et si je ne peux pas venir, comment je te préviens ?"
    elias "Tu m'envoies trois points."
    tomas "Trois points, c'est aussi ce que j'écris quand je ne sais pas quoi répondre."
    elias "Tomas, on peut pas faire un code secret avec toutes les phrases que tu utilises déjà !"
    tomas "Je suis désolé. Tu pourrais choisir quelque chose de plus inhabituel."
    elias "Une pomme ?"
    tomas "Une pomme, c'est bien. Mais il faudra expliquer à Elen qu'elle ne doit pas nous envoyer de photo de ses fruits."
    elias "... On va choisir un autre mot."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
