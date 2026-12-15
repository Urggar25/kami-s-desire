# Les Dévorés — jour 22. L'horreur passe par les réactions, jamais par l'image du corps.

label devoures_j22:
    $ current_day = 22
    $ day_id = 22
    $ cafeteria_food_level = "empty"
    $ roadmap_set_current("day_devoures_22")
    $ current_period = "Matin"
    stop music fadeout 0.6
    scene bg_chambre at adaptive_fullscreen with fade
    "J'ai mis mes chaussures hier soir pour ne pas avoir à le faire à moitié endormi. J'en ai perdu une au pied du lit quand même."
    "Je la retrouve sous le bureau. Le sac des provisions y est encore. Vide, évidemment. J'ai gardé le sac."
    think "Je devrais le jeter."
    "Je le remets sur le bureau. De l'autre côté de la cloison, quelqu'un ouvre un robinet, le coupe, puis le rouvre. Je descends le couloir avec ma chaussure mal lacée."
    call devoures_j22_iris from _call_devoures_j22_iris
    call devoures_j22_attente from _call_devoures_j22_attente
    jump devoures_j22_repas
    # Durée : 0m20 avant la première scène.

label devoures_j22_iris:
    scene bg_infirmerie at adaptive_fullscreen with dissolve
    "Sael ouvre la porte sans me demander qui c'est. Elle a dû entendre ma semelle dans le couloir."
    $ showGroup([("sael", "fatigue", .16), ("iris", "faible", .46), ("noam", "inquiet", .78)], instant=True)
    sael fatigue "Elle ne garde même plus l'eau. J'ai mis le verre là pour qu'elle n'ait pas à me demander, mais j'ai l'impression qu'elle se force juste parce que je la regarde."
    iris faible "Je suis juste là, Sael. Enfin, normalement. Si t'as un doute, vérifie le nom sur la porte."
    "Sael prend le verre, puis le repose exactement là où il était. Iris lève la main vers elle et abandonne en route."
    noam inquiet "Je peux rester un peu ?"
    iris faible "Assieds-toi si tu veux. Pas sur le tabouret, il penche. J'ai passé la moitié de la nuit à essayer de comprendre si c'était lui ou moi. C'est lui."
    sael inquiet "Nyra est au sas. Elle cherche à joindre quelqu'un en dehors du circuit de ravitaillement. Je vais voir si elle a eu une réponse."
    noam hesitation "Dis-lui qu'on n'attend pas la nourriture. Qu'on a besoin de quelqu'un. Pas juste d'une boîte avec une notice."
    sael raison "C'est déjà ce que j'ai écrit. Je vais lui dire de vive voix."
    "Sael s'en va. Iris attend que la porte se referme avant de me regarder."
    play sound "audio/sfx_door.mp3" volume 0.26
    $ showGroup([("iris", "faible", .35), ("noam", "inquiet", .70)], instant=True)
    $ close_up("iris")
    iris faible "Si quelqu'un te demande, je voulais pas qu'on fouille mes notes. Même après hier. Il y a le programme pour les enfants dessus et des trucs que j'ai écrits juste pour me souvenir, et si Tomas commence à mettre des noms de dossiers qui veulent dire quelque chose, je retrouverai plus rien."
    noam triste "Je peux lui dire de ne pas y toucher. Ça, je peux faire."
    iris fatigue "Non, parce qu'il dira oui et après il fera une copie. Je le connais. Il croit vraiment que faire une copie, ça compte pas."
    if j15_vote_shared_provisions:
        iris fatigue "Le paquet que tu m'as donné l'autre soir, j'ai essayé de le finir doucement en rentrant. Je te le dis parce que j'avais fait semblant de pas avoir faim. J'avais faim."
        noam faible "J'étais content que tu sois venue. Je te l'ai pas dit comme ça sur le coup."
        iris faible "Ben non, t'as demandé si je voulais un paquet. C'était plus simple."
    else:
        iris fatigue "L'autre soir, j'étais tellement contente de parler d'autre chose avec toi que je suis passée à la cafétéria à moitié dans mes pensées. J'y ai repensé hier. Pas à la cafétéria. À la discussion."
        noam faible "Moi aussi. J'ai encore envie de te raconter comment Juliette fait quand elle pense que je l'écoute pas. Tu me dirais si je fais pareil."
    "Elle essaie de répondre et ferme la bouche. J'approche le verre sans savoir si je l'aide ou si je recommence à l'embêter."
    iris faible "Attends. Me fais pas parler une minute."
    "Je regarde le niveau dans le verre. Je l'ai rempli jusqu'au trait qu'elle m'avait montré hier, quand elle arrivait encore à me dire combien elle voulait."
    pause 0.75
    "Sa main est toujours au bord du matelas. J'attends qu'elle la ramène sous la couverture."
    noam inquiet "Iris ?"
    "Le verre est encore dans ma main quand Sael revient avec Nyra. Je voudrais leur dire qu'Iris m'a demandé d'attendre, qu'il faut juste lui laisser un peu de temps. Sael regarde le lit et me prend le verre."
    $ showGroup([("sael", "peur", .14), ("iris", "faible", .37), ("noam", "panique", .61), ("nyra", "inquiet", .84)], instant=True)
    nyra determine "Noam. Laisse-nous de la place, tout de suite."
    "Je recule et je cogne le tabouret. Je n'arrive pas à le remettre droit."
    $ hideGroup()
    scene black
    pause 0.85
    scene bg_infirmerie at adaptive_fullscreen with fade
    "Quand Sael me fait entrer de nouveau, le tabouret est contre le mur. Le verre aussi a changé de place. Je cherche Iris des yeux, à côté du lit, comme si elle avait pu se lever pendant que j'attendais derrière la porte."
    $ showGroup([("sael", "triste", .32), ("noam", "panne", .71)], instant=True)
    sael triste "Noam... Iris est morte. Tu peux t’approcher, si t’en as envie."
    noam inquiet "Est-ce qu'elle m'a entendu, quand je lui ai demandé de me répondre ?"
    "Sael se frotte les doigts. Elle regarde le lit avant de répondre."
    sael triste "Je sais pas. Tu peux rester, même si tu ne lui parles pas."
    "Je reste debout à côté du tabouret. Quelqu'un a ramené les deux pieds d'Iris sous la couverture."
    $ hideGroup()
    return
    # Durée : environ 3m00.

label devoures_j22_attente:
    $ current_period = "Après-midi"
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with fade
    play music audio.music_grief_01 fadein 2.0 volume 0.52
    $ showGroup([("mara", "fatigue", .10), ("elen", "vide", .29), ("noam", "triste", .48), ("sael", "triste", .68), ("nyra", "fatigue", .88)], instant=True)
    "Quelqu'un a apporté de l'eau. Il y a cinq verres devant nous. Celui du milieu tremble parce que Mara remue le pied sous la table."
    elen vide "Je peux aller la voir ? Pas pour lui dire quelque chose. Juste la voir. Je suis pas entrée ce matin parce que je pensais qu'il y avait déjà trop de monde, et après j'ai commencé à débarrasser les verres d'hier."
    sael triste "Tu peux y aller. Elle est encore à l'infirmerie. Si tu veux, je viens avec toi."
    elen vide "Non. Enfin, t'as déjà passé la nuit là-bas. T'as le droit de rester assise. Tu devrais même t'allonger, on a dit ça à tout le monde depuis hier, que vous devriez vous allonger, et personne s'allonge."
    nyra fatigue "Quand tu sors, laisse la porte fermée. Il y a des allées et venues dans le couloir."
    mara agace "Des allées et venues ? Dis leurs noms si tu crois que quelqu'un va lui faire quoi que ce soit. Tu peux pas nous faire le coup des chambres encore une fois."
    nyra raison "Non, je veux éviter qu'on tombe sur elle par hasard. Tout le monde n'est pas au courant."
    mara triste "Moi j'étais pas au courant quand tu m'as dit de t'apporter une couverture. J'aurais aimé que tu me préviennes avant d'ouvrir la porte."
    "Nyra tire son verre vers elle. Elle s'apprête à répondre. Puis elle acquiesce, une seule fois."
    nyra fatigue "Oui. Pardon. J'aurais dû."
    "Elen a laissé son verre plein. Elle fait le tour de la table pour le rapprocher de Sael, comme si elle allait servir quelqu'un d'autre à sa place. Puis elle sort."
    $ showGroup([("mara", "triste", .16), ("noam", "triste", .39), ("sael", "triste", .63), ("nyra", "fatigue", .84)], instant=True)
    noam triste "Est-ce qu'elle avait froid ? Cette nuit. Je me souviens plus si on lui a laissé la deuxième couverture quand j'ai ramené la mienne."
    sael triste "Elle les avait toutes les deux. Elle mettait les pieds dehors, alors je les rentrais chaque fois qu'elle s'endormait. Elle m'a dit de la laisser tranquille. Je recommençais quand même."
    "Mara arrête de remuer sa jambe. Je crois qu'elle va parler d'Iris. Elle pousse le verre du milieu vers moi."
    mara fatigue "Bois un peu avant de te lever. Tu peux protester si tu veux, du moment que tu bois pendant que tu le fais."
    "Je bois. Pas beaucoup. Mara laisse le verre devant moi et ne dit rien sur la quantité."
    "Elias arrive dans l'encadrement. Il a toujours le tournevis qu'il prend dans l'atelier. Il le pose tout de suite sur la première table."
    $ showGroup([("mara", "triste", .10), ("noam", "triste", .29), ("sael", "triste", .48), ("nyra", "fatigue", .68), ("elias", "inquiet", .88)], instant=True)
    elias inquiet "Elle... Je viens de voir Julian. Il m'a dit qu'il fallait venir ici. Il avait l'air de pas se sentir bien, et il a oublié de dire pourquoi."
    sael triste "Iris est morte ce matin."
    pause .6
    elias surpris "Non. Attends. Elle était debout le dix-huit. Je lui avais montré un truc sur la lumière de sa chambre. On a discuté vingt minutes, elle s'agaçait parce que j'avais pas compris ce qu'elle voulait."
    mara triste "Elias..."
    elias inquiet "J'aurais pu regarder à l'infirmerie. Une alarme, un truc. J'ai vu des appareils là-bas, ils servent bien à quelque chose."
    nyra fatigue "On a essayé d'obtenir une assistance. On n'a pas la formation pour s'occuper de ce qui lui arrivait, ni les moyens. Ce n'est pas ta faute de ne pas avoir su quoi faire."
    elias inquiet "Je t'ai pas demandé de me dire que c'était pas ma faute."
    "Il s'assoit. Il ouvre la bouche plusieurs fois, puis regarde le tournevis qu'il vient de poser. Mara le pousse doucement vers lui."
    elias fatigue "Je vais le laisser là."
    "Personne ne le ramasse."
    "Elias tend la main pour récupérer le verre qu'Elen a laissé au milieu. Sael le lui passe sans protester. Il lui demande si c'était le sien. Elle dit oui, puis non. Il le boit quand même."
    elias fatigue "Je peux m'asseoir de l'autre côté, si tu veux. Je sais pas pourquoi j'ai tiré cette chaise. Elle s'asseyait jamais là, en plus."
    sael triste "Laisse-la où elle est."
    "Il s'assoit où il était. Mara attend qu'il ait fini de boire avant de reprendre son propre verre."
    "Bien après, quand on commence à se relayer pour aller chercher les autres, Elen n'est plus à l'infirmerie. Sael pense qu'elle est rentrée dans sa chambre. Mara pense le contraire parce qu'elle vient d'y passer."
    noam fatigue "Laissez, je vais refaire le tour. Je supporte plus d'être assis là de toute façon."
    stop music fadeout 1.0
    return
    # Durée : environ 2m00.

label devoures_j22_repas:
    $ current_period = "Soir"
    scene couloir_cafeteria at adaptive_fullscreen with dissolve
    play devoures_ambience "audio/sfx_clim.mp3" loop volume .08 fadein .4
    "Dans le couloir, je sens une odeur de repas chaud. Je ferme les yeux une seconde. Ça fait du bien. C'est la première chose à laquelle je pense."
    "Je fais deux pas en arrière. L'odeur vient bien de la cafétéria. Je suis presque sûr qu'en ouvrant je vais tomber sur Goumi et qu'il va m'expliquer qu'on a fait tout un drame pour rien."
    $ unlock_gallery_image("bg_cg079")
    scene bg_cg079 at adaptive_fullscreen, kd_cg_frame(.55,.65,1.0,1.045,3.0)
    pause .45
    "Deux bols, deux cuillères. Quelqu'un a aussi sorti un verre d'eau."
    "Je n'ai pas vu de table mise depuis cinq jours."
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    "Elen prend son bol et le tient contre elle. Son autre main est sur le dossier d'une chaise qu'elle a tirée pour moi."
    $ showGroup([("elen", "fatigue", .29), ("noam", "inquiet", .71)], instant=True)
    elen fatigue "J'allais te chercher. Tu veux t'asseoir ? Cette chaise-là, pas l'autre. Elle est collante et j'arrive pas à enlever le truc. J'ai frotté, pourtant."
    noam surpris "Tu l'as trouvée où, la nourriture ? Nyra a réussi à faire ouvrir le sas ?"
    elen fatigue "Non. Il y a rien au sas. Je suis passée devant, il y a toujours l'écran avec l'heure et ils ont même pas changé ce qu'il dit. T'as laissé ta clé sur la table tout à l'heure, je l'ai mise derrière ton verre."
    "Je touche ma poche. La clé est là. Je l'avais reprise sans y penser. Je ne demande pas à Elen pourquoi elle l'a regardée."
    noam inquiet "Alors c'est quoi ? Il te restait du pain, après ce que vous avez partagé hier ?"
    elen vide "Non. Il me restait rien après ça. J'ai mis deux bols parce que je savais pas si tu voudrais venir."
    "Elle tire encore la chaise. Je ne m'assieds pas. J'entends sa cuillère taper contre le bord quand elle essaie de la poser sans faire de bruit."
    noam inquiet "T'étais où, cet après-midi ? Je suis passé devant ta chambre et j'ai frappé deux fois. Sael t'a attendue."
    elen fatigue "J'ai entendu frapper la deuxième fois. Tu t'es arrêté pour refaire ton lacet, je voyais tes pieds sous la porte. Je t'ai presque ouvert. Je me suis dit que j'aurais plus de choses à te dire plus tard."
    noam inquiet "Elen. Tu m'as vu, et tu m'as laissé continuer à te chercher ?"
    "Elle écarte un peu la cuillère de mon bol. Je me demande si je devrais l'aider à la mettre droite."
    elen triste "J'ai vu Iris. La couverture lui cachait le nez. Je l'ai un peu descendue parce que j'aurais détesté qu'on me laisse comme ça. Après j'ai attendu, mais Sael n'est pas venue. Elle devait croire que j'avais besoin d'être seule."
    noam peur "Pourquoi tu me parles d'Iris quand je te demande ce qu'il y a dans ton bol ?"
    $ close_up("elen")
    elen vide "Parce que tu me demandes d'abord où j'étais. Je te raconte dans l'ordre."
    pause 0.7
    "Je regarde les deux bols. J'attends un mot de sa part qui ferait que j'aurais honte d'avoir pensé ça."
    noam panique "C'est Iris ?"
    "Elen regarde le bol qu'elle tient. Elle ferme les yeux et hoche la tête."
    call cutin("noam", expr="panique") from _call_devoures_j22_plate_cutin
    noam colere "Non. Dis-le. Je veux pas avoir mal compris un signe de tête, putain. Dis-moi si c'est elle."
    $ close_up("elen")
    elen triste "Oui."
    stop devoures_ambience fadeout .15
    pause 1.0
    "Je reconnais l'odeur que j'ai suivie dans le couloir. Elle n'a pas changé."
    "Je repousse la chaise avec mon genou. Le bruit me fait sursauter. Elen a aussi sursauté. Elle remet son bol sur la table sans en renverser."
    elen vide "J'ai mangé avant que tu arrives. Je voulais pas te faire goûter sans te dire. J'ai pensé que j'arriverais à te le dire avant que tu demandes, mais après tu m'as parlé de la livraison."
    noam peur "Tu pensais que j'allais dire merci ? Qu'on allait s'asseoir tous les deux et que ça ferait du bien à quelqu'un ?"
    elen triste "Je sais pas. J'avais arrêté de penser à toi quand j'ai mangé. C'est après que j'ai sorti l'autre bol."
    "Elle retire la chaise qu'elle m'avait avancée. Elle me regarde enfin. Elle n'essaie plus de me faire asseoir."
    elen triste "Quand j'ai vu Sael rentrer les pieds d'Iris sous la couverture, tout à l'heure, j'ai failli lui dire qu'elle avait plus froid. J'ai rien dit parce que je voulais pas qu'elle pleure. J'arrive même pas à te dire ça sans essayer de trouver quelque chose d'utile à faire après."
    noam desespoir "Tu peux pas me demander de te dire quoi faire maintenant, Elen. Je ne sais même pas pourquoi je suis encore dans cette pièce."
    "Il y a un verre propre, une cuillère et un bol devant la place qu'elle avait choisie pour moi."
    $ roadmap_set_current("devoures_choice_j22")
    $ kd_ending_checkpoint("devoures_j22")
    $ roadmap_complete("devoures_choice_j22")
    if not kd_dlc_unlocked("devoures_routes"):
        jump devoures_ending_free
    menu (screen="critical_choice", noam_expr="hesitation"):
        "Refuser le repas et partir.":
            $ devoures_choice = "refuser"
            jump devoures_ending_free
        "Dénoncer Elen devant les autres.":
            $ devoures_choice = "denoncer"
            noam determine "Je vais chercher Nyra. Ne range rien. Si tu veux dire toi-même ce que t'as fait, je te laisserai parler la première."
            scene couloir_cafeteria at adaptive_fullscreen with dissolve
            "Dans le couloir, je tombe d'abord sur Ryn. Il se décale en voyant ma tête, dans le mauvais sens. Je dois lui demander trois fois de me laisser passer."
            $ showGroup([("ryn", "agace", .30), ("noam", "inquiet", .68)], instant=True)
            ryn agace "Si ça concerne la bouffe, tu me le dis ou je te suis. C'est lassant de devoir te suivre, Noam."
            "Nyra arrive de l'autre bout du couloir. Elle me voit m'arrêter et demande à Ryn de baisser la voix. Quand je dis le nom d'Elen, plusieurs portes s'ouvrent."
            $ showGroup([("ryn", "inquiet", .16), ("nyra", "raison", .40), ("noam", "inquiet", .65), ("sael", "fatigue", .88)], instant=True)
            noam inquiet "Elle a pris Iris. Elle l'a mangée. J'étais avec elle à la cafétéria. Elle me l'a dit."
            "Personne ne repart. Derrière Nyra, j'aperçois Sael qui tient encore la couverture qu'elle venait rapporter à l'infirmerie."
            jump devoures_dlc_entry
        "Protéger Elen pour l'instant.":
            $ devoures_choice = "proteger"
            noam hesitation "Je vais pas chercher les autres. Pas maintenant. Mais si Sael demande après Iris, je ne lui raconte pas qu'elle est encore dans son lit. On va devoir lui parler."
            elen vide "Qu'est-ce que tu veux que je lui dise ? Tu viens d'entendre ce que je dis quand j'essaie de lui parler dans ma tête. Je recommence au début chaque fois."
            noam fatigue "Laisse-moi parler demain. Je sais pas encore comment. J'ai besoin que tu me laisses une nuit."
            "Elle replie sa serviette, me la tend et la reprend quand elle comprend que je ne la veux pas."
            jump devoures_dlc_entry
        "Accepter le repas en sachant ce qu'il contient.":
            $ devoures_choice = "manger"
            "Je ramène la chaise sous moi. Elen regarde derrière mon épaule. J'approche le bol et je prends la cuillère."
            noam vide "Je sais ce que c'est. Ne me dis pas le contraire après."
            "Je mange une bouchée. Elen ne touche plus à son bol."
            "Lysa entre avec les verres qu'elle a ramassés dans le couloir. Elle tend la main pour prendre mon bol et j'en saisis le bord avant elle. Je la regarde trop longtemps sans rien dire."
            $ showGroup([("elen", "vide", .17), ("noam", "panne", .50), ("lysa", "inquiet", .83)], instant=True)
            lysa inquiet "Tu le gardes, d'accord. J'allais juste rassembler la vaisselle. Je te demande pas de me montrer ce que tu manges."
            "Elle passe derrière nous pour poser les verres. Elle ne pose pas d'autre question."
            jump devoures_dlc_entry
    # Durée : environ 3m15 ; total J22 avant dénouement : environ 8m35.

label devoures_ending_free:
    $ kd_ending_checkpoint("replay_devoures_free")
    $ devoures_choice = "refuser"
    "Je laisse le bol où il est. En me levant, j'accroche la chaise. Elen tend le bras pour l'attraper, puis le ramène contre elle."
    noam triste "Je ne vais pas manger. Et je peux pas rentrer me coucher en te laissant croire que je t'ai aidée."
    elen triste "Tu veux que je parte ? Je peux attendre dans ma chambre. Je sais pas ce que je devrais faire d'autre."
    noam fatigue "Va chercher Sael si tu te sens de lui parler. Ne laisse personne toucher aux bols."
    scene bg_infirmerie at adaptive_fullscreen with dissolve
    "Je vais vérifier le lit. Je voudrais encore qu'Elen se soit trompée, ou qu'elle m'ait raconté n'importe quoi."
    $ hideGroup()
    $ unlock_gallery_image("bg_cg080")
    scene bg_cg080 at adaptive_fullscreen, kd_cg_frame(.38,.56,1.0,1.045,2.8) with dissolve
    pause .55
    "Le lit est vide. Le verre est toujours plein."
    scene bg_infirmerie at adaptive_fullscreen with dissolve
    "Quand Nyra arrive avec Sael et Elen, c'est Elen qui parle. Elle a commencé dans le couloir et on entend la fin à travers la porte avant qu'elle entre."
    $ showGroup([("elen", "vide", .15), ("sael", "peur", .39), ("nyra", "inquiet", .63), ("noam", "fatigue", .85)], instant=True)
    elen vide "Je ne veux pas expliquer comment. Je sais qu'après vous allez demander ça. C'était Iris. Noam n'a rien mangé. Moi, si."
    call reactions([("sael", "peur"), ("nyra", "degout"), ("noam", "triste")]) from _call_devoures_reactions_22_free
    sael triste "On parlait d'aller la voir. Je t'ai dit que tu pouvais y aller. Non, d'accord, ça n'a rien à voir. Je le sais."
    $ close_up("nyra")
    nyra determine "Elen, tu restes avec moi. Pas derrière une porte fermée. On va prévenir les autres, mais je ne les laisse pas venir ici en groupe. Noam, ta clé. Je veux mettre les bols au froid tant qu'on n'a pas décidé quoi en faire."
    noam determine "Non. Si tu prends la clé maintenant, demain tu pourras décider toute seule qui a le droit de manger, et si quelqu'un te demande pourquoi, tu pourras dire que c'est à cause d'aujourd'hui. La clé sera au sas, là où tout le monde la voit."
    "Je m'attends à ce qu'elle me la prenne. Elle ouvre la bouche, puis regarde Sael."
    sael raison "Je resterai avec elles. Mets-la où on pourra la trouver. Si quelqu'un prend quelque chose, son nom sera à côté du mien sur le registre."
    $ current_period = "Nuit"
    scene bg_sas at adaptive_fullscreen with dissolve
    play sound "audio/sfx_metal_clank.mp3" volume 0.16
    "Je pose la clé sous la caméra du sas. Je la retourne pour que sa tête ne cache pas le numéro du crochet. Quand Ryn arrive, je lui raconte ce qui s'est passé. Il demande que je le redise parce que Mara vient d'entrer."
    $ showGroup([("ryn", "colere", .20), ("mara", "inquiet", .46), ("noam", "fatigue", .75)], instant=True)
    ryn colere "On va quand même pas revenir s'asseoir à côté d'elle demain comme si elle avait juste piqué un bout de pain. Tu peux me dire au moins que tu comprends ça ?"
    mara inquiet "Je le comprends. Mais toi, quand tu dis qu'il faut qu'on décide ce soir, tu parles de quoi exactement ?"
    ryn agace "Je sais pas. Je croyais que j'allais savoir quand il me l'aurait dit une deuxième fois. Maintenant je veux juste qu'il arrête de le redire."
    "Mara tire le registre à elle. De l'autre côté de la vitre, le sas est toujours vide."
    mara fatigue "Alors on décide de ce qu'on sait faire. Si quelqu'un prend la clé, il y va avec quelqu'un d'autre, et ils écrivent tous les deux ce qu'ils ont sorti. Le reste... je sais pas non plus."
    noam raison "Et personne met « il nous a renseignés » dans la colonne des portions. Je veux pouvoir regarder cette page demain."
    ryn agace "J'allais pas écrire ça."
    noam fatigue "Je sais. Écris-le quand même."
    $ hideGroup()
    scene black with fade
    play music audio.music_grief_02 fadein 1.8 volume 0.56
    "Avant l'aube, on signe une seule page. On n'a pas voté sur Elen. Elle demande si elle peut rester avec nous quand même. Sael lui fait de la place."
    "Les jours suivants, je déplace ma chaise un peu plus près du point d'eau. Le vingt-six, c'est Mara qui me tend le verre. Elle ne trouve rien à redire à la quantité cette fois."
    "Le ravitaillement finit par arriver au jour vingt-huit. Deux d'entre nous comptent les portions. Puis deux autres les recomptent parce que personne n'a encore envie de faire confiance au premier nombre."
    "Je porte une assiette à Elen. Je la pose sur la table entre nous. Je ne lui dis pas que tout va bien. Je reste pendant qu'elle mange."
    "Dans le registre, à la ligne du premier repas, Nyra a écrit onze. Elle a laissé suffisamment de place pour en écrire douze. Personne n'a corrigé."
    call devoures_finish("devoures_free") from _call_devoures_finish_22_free
    return
    # Durée : environ 2m15.
