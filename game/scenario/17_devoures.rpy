default devoures_j17_helped_lock = False
default devoures_j17_brought_food = False
default devoures_j17_lysa_seen = False

label devoures_j17:
    $ current_day = 17
    $ day_id = 17
    $ roadmap_set_current("day_devoures_17")
    $ cafeteria_food_level = "empty"
    $ current_period = "Matin"
    $ devoures_j17_helped_lock = False
    scene bg_chambre at adaptive_fullscreen with fade
    "Je me suis levé un peu avant l'annonce matinale de Kami. Je n'arrivais pas à dormir plus longtemps."
    "Je reprends ma tablette et relis de nouveau le message de Nyra."
    $ devoures_j17_brought_food = False
    $ devoures_j17_lysa_seen = False
    if devoures_provisions > 0:
        menu (screen="critical_choice", noam_expr="hesitation", cc_prompt=_("Qu'est-ce que je fais du sac ?"), cc_targets={_("Garder la nourriture"): {"label": "_devoures_j17_garder_indisponible"}}):
            "Rapporter le reste à la cafétéria":
                "Je prends le sac. Je l'aurais bien mis sous ma veste, mais je vais le sortir dans cinq minutes de toute façon."
            "Garder la nourriture":
                pass
    $ current_scene_active = "_DEV17_CAFE"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_dev17_exit_chambre
    call CORRIDOR_NAVIGATION("dortoir") from _call_dev17_walk_cafe
    $ current_scene_active = None
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    $ showGroup([("mara", "agace", .14), ("ryn", "agace", .30), ("elen", "inquiet", .46), ("nyra", "raison", .64), ("noam", "fatigue", .82)], instant=True)
    $ kd_music_cue(audio.music_daily_02, fadein=1.6)
    "Elen a mis la théière au milieu de la table. À côté, Mara essaie de faire tenir une tasse sur une soucoupe trop petite."
    elen inquiet "Ah non, attends, prends-en une autre. J'ai sorti celle-là pour la jeter."
    mara agace "Elle est très bien. C'est l'anse qui est pétée, je vais pas boire par l'anse."
    elen reflexion "Y a le bord aussi. Là où tu viens de mettre ton pouce, justement."
    "Mara retourne la tasse. Elle passe le doigt de l'autre côté."
    mara surpris "Mais comment t'as fait pour l'abîmer des deux côtés ?"
    elen neutre "J'ai rien fait, moi ! Enfin, l'anse, si. Mais j'avais déjà décidé de la jeter quand elle m'est tombée des mains."
    noam sourire "Elle a dû le prendre assez mal."
    "Elen ne relève pas. Elle me pousse une soucoupe."
    elen neutre "T'as bien fait de prendre la tienne. J'ai trouvé des tisanes médicinales à l'infirmerie. Je me suis dit que ça nous apporterait peut-être quelques nutriments."
    noam reflexion "C'est surtout de l'eau chaude, non ? Ça va pas nous faire un petit-déjeuner."
    elen reflexion "Je sais. Mais si t'en veux, attends un peu : la première tasse, elle avait le goût de rien."
    mara raison "Hier, j'ai regardé un type manger des nouilles sur ma tablette. Il tournait le bol tout le temps parce qu'il voulait qu'on voie l'œuf. Sur le moment j'avais envie de lui dire d'arrêter. Après j'ai lancé la vidéo suivante."
    elen surpris "Il avait mis quoi d'autre, avec l'œuf ?"
    mara neutre "J'en sais rien. J'ai pas regardé le début. Attends, je crois qu'elle est encore ouverte."
    "Mara sort sa tablette, regarde l'écran et la repose à l'envers."
    mara fatigue "Non. Pas maintenant, en fait."
    nyra raison "La tisane, je veux bien. Y a toujours la mienne derrière le robinet ? Hier je l'ai cherchée partout alors que c'est moi qui l'avais rincée."
    elen sourire "La blanche ? Je l'ai déjà remplie. C'est celle que tu tiens."
    nyra fatigue "Ah. Merci, Elen."
    $ kd_music_cue(audio.music_suspicion, fadein=.9, fadeout=.6)
    "Ryn pousse sa soucoupe vers le bord. Il pose un emballage à côté."
    ryn colere "J'ai refait le stockage. Même les deux bacs qu'on arrive à peine à sortir. Y a rien. Et ça, j'ai trouvé ça sous le banc du couloir. Si c'est à quelqu'un, je préférerais qu'il le dise maintenant."
    call cutin("mara") from _call_devoures_j17_mara
    mara colere "C'est à moi. Il était dans la poche de mon pantalon depuis avant-hier. T'es allé le chercher dans quelle poubelle, au juste ?"
    ryn agace "Il était pas dans la poubelle. Il était coincé sous le pied du banc. Et je l'ai ramassé parce que j'ai cru qu'il venait d'être ouvert."
    mara raison "Ben tu t'es trompé. Je voulais pas le laisser là, si c'est ça qui t'intéresse. J'ai sorti ma tablette de ma poche en passant. Il a dû tomber."
    noam agace "Tu peux le reprendre, Ryn ? T'as posé le côté qui collait sur ma soucoupe."
    "Ryn reprend le papier. Elen me passe la sienne ; elle n'a pas encore bu."
    ryn raison "C'est pas pour le plaisir de fouiller dans vos merdes. Hier elle nous dit que tout a été livré. Ce matin je me relève pour chercher un truc qui aurait roulé derrière une caisse. Toi, t'arrives, tu bois ton eau. Moi, j'arrive pas à faire comme si j'avais rien entendu."
    mara agace "Tu sais rien de ce que je fais avant d'arriver ici. Et je te dois pas la liste de ce que j'avais dans mes poches."
    elen inquiet "Nyra ? Je montre la feuille d'hier ou pas ? J'ai laissé les menus de l'autre côté, du coup les gens croient que c'est ce qu'on sert aujourd'hui."
    if devoures_public_stock == 0:
        nyra fatigue "J'ai laissé la feuille ici toute la nuit. Personne n'a rien rapporté."
    if devoures_provisions > 0:
        "Je pose mon sac sur la table. Elen retire sa soucoupe pour faire de la place."
        noam hesitation "J'aurais dû venir hier. Il y a tout ce qu'il me reste dedans."
        nyra raison "Tout ? Attends, ne le vide pas. Elen, tu peux compter avec moi ? Noam, regarde aussi avant de partir."
        $ devoures_public_stock += devoures_provisions
        $ devoures_provisions = 0
        $ devoures_requisition_choice = "total"
        $ devoures_reported_provisions = True
        $ devoures_j17_brought_food = True
        elen neutre "Je note que c'est lui qui les a apportés ?"
        nyra raison "Oui. Et sépare ça des parts qu'on donnera. Personne n'a besoin d'apporter quelque chose pour en avoir une."
    if devoures_public_stock > 0:
        nyra raison "Oui, celle avec les noms. Des petits paquets, on en a [devoures_public_stock], pas de quoi faire douze repas. C'est ce qu'on nous a rapporté. Je les mets dans le distributeur réfrigéré. On les sortira ensemble, pas pendant qu'on se crie dessus."
    else:
        nyra raison "Mets-la à l'endroit. Pour le moment, il n'y a pas un paquet à sortir. Ni du stockage, ni du frigo. Je peux te le dire devant tout le monde si c'est ce qu'il te faut."
    ryn colere "Mais s'il reste de la bouffe dans les chambres, on attend quoi ? Que les gens aient fini de la manger ?"
    nyra raison "On a dit hier qu'on ne rentrerait pas chez les autres. Si tu veux changer ça, fais venir les autres et demande-leur. Là, tu demandes à Elen de te regarder fouiller chez Mara."
    ryn agace "J'ai pas dit que j'allais chez Mara."
    mara agace "Non, t'as juste ramené mon emballage à table."
    ryn raison "Bon, si je frappe chez toi et que tu me laisses entrer, je peux te demander ce qu'il te reste ? Ou c'est déjà interdit aussi ?"
    nyra raison "Tu peux poser une question. Et quand la réponse te plaît pas, tu rentres dans ta chambre. C'est pas compliqué."
    elen reflexion "Moi j'aimerais bien qu'on me dise avant de venir. Je suis en train de faire sécher des trucs sur la porte de mon placard. Enfin, ça n'a rien à voir avec les provisions."
    "Elen replie la feuille qui dépassait sous la théière. Personne ne lui demande ce qui sèche."
    $ wide_shot(t=.12)
    noam reflexion "Ryn, tu voulais savoir qui avait mangé ce qu'on avait reçu. Là tu veux qu'on te laisse entrer chez les gens. Qu'est-ce que tu vas faire si quelqu'un te dit oui pour pas avoir l'air de cacher un truc ?"
    ryn colere "Je vais essayer de comprendre, Noam. Quand on se partage une ration à trois, chez moi, on sait au moins qui a pris quoi. Ici, on nous dit qu'il y avait assez pour quinze et j'ai l'impression d'être le seul qui trouve dingue qu'on ne puisse rien vérifier."
    mara colere "Non, t'es juste le seul à faire le tour des poubelles."
    ryn colere "T'es pas obligée de rester si t'as rien d'autre à dire."
    call cutin("mara") from _call_devoures17_mara_sortie
    mara colere "Tu veux me mettre dehors pour un bout de plastique ? Vas-y. Dis-le sans le regarder."
    elen inquiet "Mara, attends. Tu peux reprendre la tasse. Je t'en trouverai une autre si elle te coupe."
    nyra colere "Ryn, tu ne fais sortir personne. Mara, j'ai besoin que tu restes pour parler du frigo. Si tu veux partir, tu pars, mais on ne recommence pas cette discussion dans le couloir."
    mara agace "Ben restez-y, à votre table. J'ai passé la moitié de la nuit à lire les messages d'hier et j'en ai marre."
    ryn agace "Moi aussi j'en ai marre. Ça m'a pas donné à bouffer."
    call reactions([("elen","inquiet"),("noam","surpris"),("nyra","colere")]) from _call_devoures17_mara_depart
    "Mara recule sa chaise. Elen se lève aussi, puis se rassoit quand Mara passe derrière elle sans la regarder."
    $ showGroup([("ryn","agace",.15),("elen","inquiet",.38),("nyra","raison",.63),("noam","fatigue",.83)], instant=True)
    elen inquiet "Je lui laisse sa place ?"
    noam fatigue "Ouais. Attends qu'elle revienne. Y a personne qui veut sa chaise."
    ryn raison "J'ai vraiment trouvé le papier sous le banc, hein. J'avais pas besoin de le raconter comme ça. Mais je l'ai pas pris dans sa poubelle."
    nyra raison "Repose-le. On va régler un truc sur lequel on peut encore faire quelque chose. À la prochaine livraison, qui sera là quand on ouvrira les caisses ? Moi je veux que ce soit noté avant que les gens se servent."
    noam reflexion "Et entre deux services ? On va pas faire dormir quelqu'un devant le frigo. Enfin, j'espère que c'est pas ce que t'allais me demander."
    nyra raison "Non. Le verrou électronique, c'était pour hier soir. Elias regarde si on peut mettre un cadenas sans percer la porte. Je veux savoir si quand on l'ouvrira, il y aura quelqu'un d'autre que moi à côté."
    ryn raison "Ça oui. J'veux bien venir quand on ouvre. Mais le jour où j'arrive trop tard, je veux pas qu'on me dise que tout le monde a déjà mangé et que j'avais qu'à me lever."
    "Elen décroise les bras pour lui tirer la feuille. La tasse de Mara racle le bord."
    $ showGroup([("ryn","agace"),("elen","inquiet"),("nyra","raison"),("noam","fatigue"),("mara","agace")], instant=True)
    "Mara revient prendre sa tasse. Elle se penche au-dessus de la chaise sans se rasseoir."
    mara agace "J'ai oublié ça. Finissez, je voulais pas vous interrompre."
    elen neutre "Si tu veux on note les parts pendant qu'on les donne. Comme ça, si quelqu'un arrive tard, il peut demander la sienne. J'ai déjà fait une colonne, regarde."
    mara reflexion "Note qui a pris, à quelle heure et combien. Me demande pas de signer que j'en avais besoin. Et laisse la feuille là, que j'aie pas à venir demander à Nyra de me la montrer."
    nyra raison "Tu peux la lire ici. Si tu vois un truc qui va pas, tu nous le dis avant d'emporter la feuille. Ça me va."
    ryn raison "On met une heure de côté pour les gens qui dorment ? Je peux pas promettre d'être là à chaque fois. Personne peut."
    noam raison "On garde leur part. Si elle est encore là à l'heure d'après, on va les chercher. Au pire, on frappe. C'est tout ce que je voulais dire tout à l'heure."
    mara neutre "Bah voilà. Frappe pour ça, je t'ouvrirai."
    "Ryn baisse les yeux sur le papier. Mara boit par le côté qu'Elen lui a montré."
    nyra raison "Elen, garde-la ici, la feuille. Noam, si tu passes vers l'atelier, tu peux aller voir Elias ? Il voulait que je vienne avant midi. J'ai pas vu l'heure."
    noam raison "Je vais y aller. Laisse-moi finir ça au moins."
    elen neutre "Je peux t'en remettre un peu avant."
    noam fatigue "Ça va, merci. Je crois qu'elle est juste à la bonne température."
    $ hideGroup()
    $ current_period = "Après-midi"
    stop music fadeout .65
    $ current_scene_active = "_DEV17_ATELIER"
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_cafeteria") from _call_dev17_exit_cafe
    call CORRIDOR_NAVIGATION("cafeteria") from _call_dev17_walk_atelier
    $ current_scene_active = None
    scene bg_maintenance at adaptive_fullscreen with dissolve
    $ kd_music_cue(audio.music_comedy_02, fadein=1.0, fadeout=.7)
    $ showGroup([("elias", "reflexion", .27), ("noam", "neutre", .69)], instant=True)
    "Elias a étalé une serviette sur l'établi. Il me voit poser la main au bord et ramène la serviette vers lui."
    elias raison "Le coude ailleurs. Pardon. J'ai mis les petites pièces dans l'ordre et j'en ai déjà retrouvé une dans ma manche."
    noam surpris "Ah. Je croyais que t'avais fini. Nyra m'a dit de voir si tu cherchais encore quelqu'un."
    elias reflexion "Le vieux verrou ferme. Ce que j'ai pas fini, c'est ce qui va autour de la poignée. Je veux pas faire un trou dans la porte juste pour apprendre après que ça marche pas. Là tu regardes les pièces séparées, me dis pas encore que c'est énorme."
    noam neutre "J'allais pas le dire."
    elias agace "T'as rapproché les mains pour voir si ça tenait entre les deux. Je t'ai vu."
    noam sourire "Je regardais si j'allais devoir te le porter. T'avais l'air d'avoir prévu que je le fasse."
    "Elias me passe le corps du cadenas. Il récupère une petite pièce avant que je referme les doigts."
    elias raison "Celle-là reste ici. Quand tu la secoues, t'as l'impression qu'elle rentre, mais elle bloque à la moitié. J'ai passé dix minutes à accuser l'autre pièce."
    noam reflexion "Ça t'arrive de finir un truc du premier coup ? Je te demande sérieusement. Chez moi je change un bout et y a plus rien qui ferme."
    elias sourire "Mon père avait deux tiroirs. Un pour les trucs à réparer, l'autre pour ceux auxquels j'avais déjà touché. Il a essayé de mettre des étiquettes un jour. J'ai cru que c'était pour que je termine sa pile à lui."
    noam surpris "T'as fait les deux ?"
    elias reflexion "J'ai commencé par une horloge. Elle allait trop vite. J'avais huit ans et je trouvais ça logique d'enlever une aiguille pour ralentir le reste."
    noam sourire "T'as pris laquelle ? Attends, j'essaye de voir ce qui se passerait si tu gardais seulement..."
    elias neutre "Celle des minutes. Ma mère a appelé depuis le salon pour me demander l'heure. J'avais déjà remis l'horloge au mur, alors je lui ai crié de regarder. Je sais pas ce que j'espérais."
    noam reflexion "Elle a regardé ?"
    elias sourire "Elle a avancé le départ d'une demi-heure. Mon père est allé chercher sa veste. Moi aussi, j'ai mis la mienne. J'avais pas envie que ce soit moi qui lui dise."
    "Elias retourne une plaque. Il me laisse tenir l'autre pendant qu'il cherche son feutre."
    noam raison "T'as réparé l'horloge au moins ?"
    elias neutre "Mon père a retrouvé l'aiguille dans le tiroir des couverts. J'avais pas du tout pensé qu'elle pouvait encore servir."
    noam sourire "Tu poses où les trucs dont t'as plus besoin, maintenant ?"
    elias agace "Là, où tu viens de poser ta main. Tu peux me lâcher avec ça pendant que je marque ?"
    "Je retire mon pouce. Kael entre avec un chiffon plié en quatre."
    $ showGroup([("elias","reflexion",.18),("noam","neutre",.47),("kael","neutre",.8)], instant=True)
    kael neutre "Je te rapporte ce que j'ai pu récupérer. La plaque du dessous est toujours au salon, je la prends en repartant."
    elias surpris "Tu l'as déjà démontée ? J'avais dit de me dire si le bouton restait coincé, pas de l'ouvrir."
    kael reflexion "J'ai appuyé avec le coin de la tablette. Ça restait coincé et la coque était déjà entrouverte. J'ai tiré un peu dessus. La manette a pas fait de bruit tant qu'elle était sur mes genoux."
    noam sourire "Et quand tu t'es levé ?"
    kael neutre "J'aurais dû rester assis."
    "Une vis roule dans un pli du chiffon. Elias avance son bac pour qu'elle tombe dedans."
    elias agace "Voilà, laisse ça ici. Va chercher le dessous, et si tu trouves une vis au salon, ramène-la même si tu penses qu'elle est pas à toi. On regardera après."
    kael raison "Ça marche. Je peux t'aider à finir ici avant ? Nyra avait demandé qu'on le fasse ensemble."
    elias raison "T'as fait ta part en trouvant la plaque. Là si quelqu'un me parle et que Noam bouge en même temps, je vais tout poser et partir me laver les mains. Je sais très bien que je le ferai."
    noam neutre "Je bouge pas. Je te préviens juste que ça commence à peser."
    kael sourire "Je reviens avec le couvercle, alors. M'attends pas pour manger."
    "Kael s'arrête sur le pas de la porte. Il avait dû dire ça machinalement. Elias a déjà remis le nez sur la pièce."
    elias raison "Prends le bac avec toi si t'as des trucs à ramener. Tu remets rien dans le chiffon."
    $ showGroup([("elias","reflexion",.27),("noam","neutre",.69)], instant=True)
    noam reflexion "Tu lui referas vraiment sa manette ?"
    elias neutre "Oui. Hier il a passé toute une course à tourner à gauche et il a cru que c'était lui qui savait plus jouer. J'aurais pu lui dire que j'avais remarqué le bouton."
    noam raison "Mais t'as préféré le regarder tourner à gauche."
    elias sourire "Au début, oui. Bon, t'as encore tes deux mains ? J'ai juste trois repères à vérifier."
    menu:
        "Aider Elias à essayer le montage.":
            $ devoures_j17_helped_lock = True
            noam reflexion "Dis-moi ce que je tiens. J'ai pas envie de te décaler tes marques une deuxième fois."
            elias raison "Le corps, à plat. Garde tes doigts sur les côtés, je vais tirer. Si on le tient de travers, on va se dire que ça ferme et on s'en apercevra quand il sera sur le frigo."
            "Il glisse sous mon petit doigt la feuille qu'il avait coincée sous la serviette."
            elias raison "Regarde les trois dessins. Tu me dis lesquels vont ensemble, je teste en même temps. Ça m'arrange que tu les lises, moi j'en ai deux que je vois pareils à force."
            call devoures_lock_calibration from _call_devoures_lock_calibration
            if _return:
                elias sourire "Oui, c'est le troisième. Attends, garde ta main comme ça. Je l'avais tourné dans l'autre sens sur mon premier dessin, maintenant je sais pourquoi ça m'énervait."
                noam sourire "Je pensais que tu l'avais fait pour voir si je suivais."
            else:
                elias neutre "Laisse, je vais remettre les pièces devant moi. T'as pas besoin de garder le bras en l'air pendant que je cherche. Donne-moi juste la feuille."
                "Je la pose devant lui. Il la tourne pour la lire dans le même sens que les pièces."
            "Elias essaie encore. Un morceau tombe sous l'établi ; il le voit aussi et prend le temps de le remplacer avant de tirer de nouveau."
            elias sourire "C'est bon. Tu peux lâcher. Enfin, pose-le d'abord, tu m'as compris."
        "Préparer le comptage pendant qu'Elias termine.":
            noam raison "Je vais reprendre la liste d'Elen pendant que tu termines. Y en a déjà un qui a cru que son nom en bas voulait dire qu'il passerait en dernier."
            "J'ai commencé à recopier la feuille quand Elen passe la tête par la porte. Elle tient le carnet sous son bras et une page pliée dans chaque main."
            $ showGroup([("elias","reflexion",.18),("noam","neutre",.47),("elen","inquiet",.8)], instant=True)
            elen inquiet "Ah, c'est toi qui l'as. J'ai voulu laisser la feuille près des menus, mais une personne m'a demandé où elle devait signer pour avoir sa part. C'était pas du tout pour ça. J'avais juste noté qui était venu hier."
            noam reflexion "T'as commencé une autre liste ? Fais voir, j'ai peut-être recopié la mauvaise."
            elen reflexion "Non, c'est la bonne. Sur celle-là j'avais mis tout le monde et j'ai entouré les noms que j'avais déjà sur l'autre page. Comme ça je pouvais m'y retrouver quand on me posait une question."
            noam raison "Mais quelqu'un qui la voit sans toi, il va croire qu'un nom entouré, c'est la personne qu'on sert d'abord. Attends, on peut garder ce que t'as écrit. On range juste pas les deux ensemble."
            "Elen tient le carnet par la tranche. On reprend les entrées d'hier sur la première feuille. Sur l'autre, je laisse la place pour les parts, sans entourer personne."
            elen neutre "D'accord. Celle pour les parts reste en bas et je garde le nombre de paquets à côté. Je peux dire aux gens pourquoi, au lieu de leur courir après avec les deux feuilles."
            elias agace "Prenez une feuille, trois feuilles, je m'en fiche. Je veux juste récupérer celle qui est sous ton coude, Noam. J'ai écrit au dos."
            noam sourire "Tiens. On prend le carnet, ça nous évitera de te piquer le reste."
            elen sourire "Je vais le laisser à côté du frigo. Si quelqu'un me demande de s'inscrire, au moins je saurai quoi lui répondre."
            "Elen attend que je lui rende son crayon avant de repartir."
            $ showGroup([("elias","reflexion",.27),("noam","neutre",.69)], instant=True)
            elias sourire "Regarde une seconde. Pas les noms, là. J'ai tiré dessus deux fois et j'ai failli déplacer l'établi. Là, ça tient."
    "Quand il pousse le cadenas vers moi, la serviette vient avec. Je tire dessus pour la dégager. Elias me fait signe d'attendre, tourne la clé et tend l'oreille."
    elias reflexion "Remue pas la serviette, attends. Je l'entends pas quand tu fais ça."
    stop music fadeout .5
    play sound "audio/sfx_metal_clank.mp3" volume .24
    pause .4
    $ close_up("elias", t=.11)
    elias sourire "Voilà. Celui-là je l'entends. Avant ça faisait juste le bruit de ma main qui glissait dessus."
    noam surpris "C'est ça, la clé ? Je voyais un truc à peu près de la taille du cadenas."
    $ release_cam(t=.16)
    elias raison "Non, et mets-la pas avec tes affaires tout de suite. Je veux la passer à Nyra devant vous. Dis-lui de tenir le cadenas droit si ça coince, sinon elle va croire qu'elle doit forcer."
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    stop music fadeout 1.0
    $ showGroup([("nyra", "raison", .16), ("elias", "fatigue", .38), ("mara", "neutre", .57), ("noam", "reflexion", .79)], instant=True)
    play sound "audio/sfx_metal_clank.mp3" volume .38
    $ hideGroup()
    scene bg_devoures_cafeteria_locked at adaptive_fullscreen
    $ showGroup([("nyra", "raison", .16), ("elias", "fatigue", .38), ("mara", "neutre", .57), ("noam", "reflexion", .79)], instant=True)
    if devoures_public_stock > 0:
        "Le cadenas tape contre la porte. Derrière la porte du distributeur, il y a les paquets qu'on a mis de côté pour le partage. J'ai encore la feuille d'Elen en tête. J'aimerais bien que ce qu'elle a noté prenne plus de place."
    else:
        "Le cadenas tape contre la porte. J'ai vu l'intérieur avant qu'Elias la referme. Même le bac du bas est vide."
    nyra raison "Tu l'as, la deuxième clé ? Je voudrais qu'on voie laquelle ferme avant que les gens arrivent."
    elias raison "Y en a qu'une. J'ai repris le cylindre comme je l'ai trouvé. Si je pouvais faire un double là tout de suite, je te le ferais. Si on perd celle-là, il faut que je le redémonte."
    mara reflexion "Toi, tu sais l'ouvrir quand elle coince. Tu pourrais la garder, ça éviterait de se passer les instructions."
    elias surpris "Je veux bien montrer comment ça marche. Je veux pas que tout le monde vienne me chercher pendant que je bosse. C'est pas pareil. J'ai déjà failli rester enfermé dehors avec mes propres outils l'autre soir."
    noam reflexion "Pourquoi on la mettrait pas quelque part avec la feuille ? Enfin pas dessus. Un endroit où personne a besoin de venir nous demander."
    nyra raison "Tu proposes que tout le monde puisse y aller seul ? C'est exactement ce qu'on veut éviter. Celui qui l'a ne décide pas qui mange. Il ouvre devant une deuxième personne et on regarde ce qu'on sort."
    mara neutre "Je veux voir la feuille même quand c'est toi qui ouvres, Nyra. C'est pas parce qu'on se parle bien maintenant que je vais approuver sans lire."
    nyra raison "C'est pour ça que je veux pas la garder moi-même. Noam, tu peux la prendre ? On s'était dit que j'annoncerais les ouvertures. J'aimerais bien que ce soit pas aussi moi qui ai la clé."
    call reactions([("noam", "surpris"), ("mara", "reflexion"), ("elias", "inquiet")]) from _call_devoures_j17_key_handoff
    noam surpris "Attends, moi ? Je t'ai proposé un endroit justement pour qu'on n'ait pas à choisir quelqu'un."
    if devoures_j17_brought_food:
        nyra raison "Tu es le seul à avoir apporté de quoi partager. Et je ne veux pas être celle qui fixe l'heure et ouvre la machine. Ça te va pour aujourd'hui ?"
    if devoures_j17_helped_lock:
        elias raison "Il a tenu le cadenas pendant que je l'ajustais. Si ça coince, au moins il a vu ce que je fais avec l'autre main. Si c'est moi qui le garde, vous allez quand même devoir me trouver à chaque fois."
        nyra raison "Et tu étais avec moi pour le relevé hier, Noam. Si ça devient trop, tu viens me voir et on choisit quelqu'un d'autre devant tout le monde."
    else:
        nyra raison "Elen m'a montré vos deux feuilles en arrivant. Quelqu'un lui demandait déjà s'il fallait donner un paquet pour avoir son nom sur la liste. Elle lui a répondu toute seule. Ça m'a arrangée qu'elle sache quoi lui dire."
        noam neutre "Elle savait très bien quoi noter. On a juste séparé ce qui rentre de ce qui sort."
        nyra raison "Oui. Et je préfère te demander à toi qu'à quelqu'un qui n'a pas vu le relevé. Si ça devient trop, tu viens me voir et on choisit quelqu'un d'autre devant tout le monde."
    noam agace "C'est pas la quantité qui me fait peur. Si Mara vient me chercher et que je lui dis d'attendre parce qu'il manque le témoin, elle va entendre que je lui ai dit non."
    mara raison "Si t'es en train de dormir, oui, je vais probablement gueuler. Mais si t'as pas le droit d'ouvrir, dis-le-moi avant de sortir de ta chambre. Je vais pas descendre jusqu'ici pour apprendre la moitié de la règle."
    elias raison "Et ne la prêtez pas pour que quelqu'un fasse gagner du temps. Si on la cherche dans quatre poches, je démonte pas le truc pour la retrouver ensuite sous la théière."
    nyra raison "Pas de prêt. Si la personne désignée doit changer, on le dit aux autres. Et si quelqu'un te demande une part de plus, Noam, tu n'as pas à répondre à ma place."
    noam raison "Je peux te la rendre même si personne d'autre n'en veut ?"
    nyra raison "Oui. Tu n'as pas à dormir devant le frigo en attendant. Je veux juste savoir qui l'a. Je dirai la même chose à Ryn, qu'il soit d'accord ou pas."
    mara agace "Dis-lui toi. Si c'est moi qui lui raconte, on va reprendre la conversation d'avant le café. Enfin, avant l'eau."
    elias sourire "Tu veux l'essayer avant de partir, Noam ? Ça m'arrangerait de pas devoir retrouver tout le monde parce que tu l'as jamais tournée."
    "Elias pose la clé sur le bord du comptoir. Je mets la main dessus avant qu'il la repousse vers Nyra."
    noam raison "D'accord. Je la garde pour l'instant. Mais quand on expliquera aux autres, tu restes avec moi, hein."
    nyra raison "Oui. Et Elen aura la feuille, pas toi."
    mara neutre "Bon. Ouvre une fois devant nous, qu'on entende à quoi ça ressemble. Après je vais leur dire qui l'a, qu'ils arrêtent de demander à Elen."
    "Je tourne dans le mauvais sens. Elias ne dit rien ; il redresse juste le cadenas du bout de la main. Le deuxième coup, ça s'ouvre."
    if devoures_public_stock > 0:
        "Elen revient avec son carnet. Sael l'aide à partager les paquets devant Nyra et moi. Elen attend que la dernière personne ait pris sa part avant de barrer le chiffre. Il ne reste rien à remettre au frigo."
        $ devoures_public_stock = 0
    "Je referme le cadenas. Elias reprend sa serviette. Mara est en train de rentrer sa tablette dans sa poche quand Ryn s'arrête à côté du frigo."
    $ showGroup([("nyra","raison",.15),("mara","neutre",.37),("noam","reflexion",.60),("ryn","agace",.82)], instant=True)
    $ kd_music_cue(audio.music_anxiety, fadein=1.35)
    ryn raison "C'est toi qui l'as ? J'ai croisé Sael. Elle m'a dit que vous aviez fini. Je pensais qu'on me préviendrait avant de fermer."
    nyra raison "On vient de finir. Elen a le relevé ; elle est partie chercher son crayon. Tu veux savoir ce qui est sorti ?"
    ryn agace "Je veux juste voir ce qui reste. Vous me dites tous que c'est vide. Ce matin aussi, j'aurais pu vous croire et rester dans ma chambre. J'y suis allé quand même."
    "Ryn montre du doigt le bas de la porte. Il ne touche pas au cadenas."
    noam reflexion "Pourquoi tu demandes à moi ? Elles étaient toutes les deux là quand on a fermé."
    ryn raison "Parce que c'est toi qui peux ouvrir. Je demande pas que tu me laisses tout seul avec. Mara peut rester, si elle veut."
    mara raison "Je peux rester. Mais tu lui demandes déjà de rouvrir alors qu'il a pas fini de ranger la clé."
    nyra raison "Le frigo est vide. Si tu veux le montrer, Noam, tu le fais devant Mara ou moi. Tu ne donnes pas la clé. Et personne ne note un retrait si personne ne se sert."
    $ close_up("noam", t=.11)
    "J'allais dire à Nyra de le faire elle-même. Je l'ai toujours dans la main, la clé."
    menu:
        "Ouvrir pour Ryn devant Mara.":
            $ release_cam(t=.16)
            noam raison "Je te montre. Mara, reste à côté, s'il te plaît. Je vais essayer sans qu'Elias tienne le cadenas cette fois."
            mara neutre "Je suis là. Évite de le poser sur la feuille, elle a déjà une tache d'eau."
            play sound "audio/sfx_metal_clank.mp3" volume .24
            $ hideGroup()
            scene bg_devoures_cafeteria_table at adaptive_fullscreen
            $ showGroup([("nyra","raison",.15),("mara","neutre",.37),("noam","reflexion",.60),("ryn","reflexion",.82)], instant=True)
            "Le cadenas reste dans ma main. Ryn se baisse pour tirer le bac du bas. Il le ressort un peu plus loin que moi tout à l'heure, puis le remet en place."
            ryn neutre "C'est bon. J'avais pas besoin que tu sortes les étagères. Je voulais surtout qu'on me le dise pas depuis l'autre bout de la pièce."
            noam agace "Je sais. T'es pas obligé d'en faire un truc à raconter à tout le monde."
            ryn raison "Je vais le dire à ceux à qui j'ai dit que j'avais pas vu. Ils me le redemanderont, sinon."
            "Je referme la porte. Il me tient le bord le temps que je repasse le cadenas dans la poignée."
            play sound "audio/sfx_metal_clank.mp3" volume .29
            $ hideGroup()
            scene bg_devoures_cafeteria_locked at adaptive_fullscreen
            $ showGroup([("nyra","raison",.15),("mara","neutre",.37),("noam","reflexion",.60),("ryn","neutre",.82)], instant=True)
            mara raison "Si tu leur racontes, précise que j'étais là. J'ai pas envie que le prochain vienne lui demander de lui ouvrir pendant qu'on a le dos tourné."
            ryn raison "Je leur dirai. J'aurais pas voulu que tu partes, là."
            "Mara regarde Ryn. Elle ressort sa tablette au lieu de répondre. Sur son brouillon pour les autres, elle ajoute son nom à côté de celui de Ryn."
        "Attendre Elen et lui montrer le relevé.":
            $ release_cam(t=.16)
            noam raison "On vient de le fermer. Attends Elen deux minutes. Si c'est ce qui a été partagé que tu veux savoir, elle a signé la feuille."
            ryn agace "C'est pas la feuille que je demande. T'as peur que je prenne quoi, puisque tu me dis qu'il y a rien ?"
            noam agace "J'ai pas peur que tu prennes un truc. J'ai pas envie de rouvrir pour le premier qui arrive, puis pour le deuxième. Tu voudrais que je le fasse pour eux aussi ?"
            "Ryn ne répond pas. Elen pose son carnet entre nous et montre l'endroit qu'elle vient de remplir."
            $ showGroup([("nyra","raison",.12),("mara","neutre",.31),("noam","reflexion",.50),("elen","inquiet",.68),("ryn","agace",.86)], instant=True)
            elen neutre "Là, c'est ce qui a été distribué. Après, le frigo était vide. J'ai mis mon nom en bas parce que c'est moi qui l'ai noté. Si c'est pas assez lisible, je peux le refaire."
            ryn raison "C'est lisible, Elen. Je lui ai demandé parce que je voulais le voir, pas parce que je pensais que tu savais pas écrire."
            elen inquiet "Tu veux que je laisse la page ouverte quand même ? Si quelqu'un d'autre te demande, tu pourras lui montrer."
            ryn fatigue "Laisse-la. Le jour où on ouvre pour de vrai, prévenez-moi avant de fermer. Je vais pas revenir tous les soirs te demander, Noam."
            "Ryn lit encore la dernière ligne. Il ne reprend pas la chaise qu'il avait écartée pour se pencher."
            mara raison "Je vais envoyer l'heure à tout le monde la prochaine fois. Pas juste à ceux qui sont déjà debout. Mais ça change rien à ce qu'il nous reste ce soir, Ryn."
            "Ryn hoche la tête et s'en va. Elen laisse le carnet ouvert, à l'endroit où il regardait."
    "Ryn s'éloigne sans ajouter un mot. Je range la clé, et je laisse la feuille là où Elen l'a mise."
    $ hideGroup()
    stop music fadeout .9
    $ current_period = "Soir"
    scene bg_chambre at adaptive_fullscreen with dissolve
    $ hideGroup()
    $ showGroup([("noam","neutre",.34),("kael","neutre",.68)], instant=True)
    "Kael me tient la porte le temps que je rentre. Je le remercie en avançant et je réalise qu'il attend encore sur le seuil."
    kael reflexion "J'ai retrouvé le dessous de la manette. Je l'avais rangé pour qu'on marche pas dessus. J'ai tellement bien rangé le truc qu'Elias m'a demandé de vérifier si j'avais pris le bon."
    noam sourire "Il l'a remise en état, du coup ?"
    kael neutre "Il avait presque fini quand j'ai ramené les vis. Il m'a demandé de pas les poser une par une devant lui. Je croyais que je l'aidais en faisant ça."
    noam reflexion "Je crois qu'il préfère quand on reste juste à côté. Il m'a enfin dit où mettre mes mains après que j'ai arrêté de lui demander."
    kael sourire "Moi il m'a montré la porte. C'était assez clair aussi."
    "Je me pousse de la porte. Kael reste là où il est."
    $ kd_music_cue(audio.music_friendship_01, fadein=1.8)
    kael reflexion "Tu veux qu'on fasse une partie quand elle remarchera ? J'ai pas demandé aux autres. Je voulais voir si toi t'en avais envie d'abord. J'ai pas vraiment eu le temps de te parler depuis le vote."
    noam fatigue "J'allais te dire que je suis crevé. Je me suis assis quinze minutes aujourd'hui et j'ai pas arrêté de regarder la porte du frigo. J'aurais sans doute fait pareil si j'étais resté ici."
    kael neutre "On est pas obligés de jouer longtemps. J'ai passé une heure à ouvrir mon placard et à me dire que j'avais oublié un truc. À un moment j'ai regardé dans la boîte où je mets les câbles. Je savais très bien ce qu'il y avait dedans."
    noam reflexion "T'as rien demandé à Nyra ? Elle était encore en bas quand je suis parti."
    kael raison "J'avais rien à lui demander. Enfin si, j'avais faim. Elle allait me dire qu'elle aussi, et je serais rentré. Là je te propose juste de reprendre la course où on s'est arrêtés."
    noam neutre "À deux, alors ? Mara voulait sa revanche, il me semble."
    kael sourire "On peut lui demander. La dernière fois elle me demandait quel bouton faisait klaxonner. Je lui ai dit qu'elle l'avait désactivé dans les réglages. Elle y est retournée au moins deux fois."
    noam surpris "Mais y en a vraiment un ?"
    kael neutre "Non. J'avais juste envie qu'elle arrête de me rentrer dedans le temps que je reparte. Je sais pas pourquoi j'ai continué quand elle m'a dit qu'elle trouvait rien."
    noam agace "Tu lui diras avant de relancer, s'il te plaît. Je vais pas la regarder faire le tour des menus en sachant et rien dire."
    kael sourire "D'accord. Tu lui demandes de jouer, alors ? Si je lui envoie le premier message elle va penser que j'ai encore changé un truc."
    noam sourire "Ouais. Quand Elias aura fini. Pas maintenant, je crois que je vais me coucher."
    kael neutre "Ça marche. J'avais surtout envie de savoir si t'étais partant. Bonne nuit, Noam."
    noam neutre "Bonne nuit. Et prends pas un tournevis pour le bouton s'il coince encore."
    "Kael lève le chiffon qu'il a gardé dans une main comme pour me le montrer. Je ferme la porte."
    $ hideGroup()
    "Sur ma tablette, Julian a recopié la demande de ravitaillement qu'il vient d'envoyer à Kami. Je commence à écrire « tu nous diras si elle répond » dans la messagerie. J'efface. Il sait bien qu'on attend."
    "Je m'assieds. La clé me pique à travers le pantalon. Je la change de poche et je me rassieds pour voir."
    stop music fadeout .7
    "Je tire le tiroir. Avant que j'aie le temps de regarder dedans, ma tablette vibre. Je la pose sur mes genoux."
    call messenger_play("iris", "iris", [
        ("iris", _("Je repensais au sac. T'as fini par le descendre ?")),
    ], objective_text=_("Lire le message d'Iris")) from _call_devoures_j17_iris_sms
    menu:
        "Lui dire ce que j'ai fait du sac.":
            if devoures_requisition_choice == "total" or devoures_provisions <= 0:
                $ _devoures_j17_iris_replies = [("noam", _("J'ai tout donné. J'ai plus rien dans le tiroir.")), ("iris", _("Ok. J'ai vu ton nom sur la feuille. Je savais pas que t'avais tout mis.")), ("iris", _("Merci de me l'avoir dit."))]
            elif devoures_requisition_choice == "partiel":
                $ _devoures_j17_iris_replies = [("noam", _("J'en ai donné un. J'ai gardé le reste.")), ("iris", _("Ah ok. J'ai vu qu'il y en avait un sur la feuille. Je savais pas si t'en avais plus.")), ("iris", _("C'était juste ça que je voulais savoir."))]
            else:
                $ _devoures_j17_iris_replies = [("noam", _("J'ai gardé le sac. Il est dans le tiroir.")), ("iris", _("D'accord. J'allais pas te demander de le donner.")), ("iris", _("J'attendais juste que tu me le dises."))]
        "Lui dire que je lui répondrai demain.":
            $ _devoures_j17_iris_replies = [("noam", _("Je te dis demain ? J'arrive plus à réfléchir.")), ("iris", _("Ouais. Si tu me vois demain, viens me le dire toi. J'ai pas envie de te le redemander.")), ("iris", _("Bonne nuit Noam."))]
    $ messenger_begin("iris", "iris", _devoures_j17_iris_replies, _("Continuer la conversation avec Iris"), notify=False)
    show screen messenger_conversation
    call screen messenger_objective_gate
    $ _devoures_j17_iris_replies = None
    "Je repose la tablette face contre le bureau. Le tiroir est toujours ouvert."
    if devoures_provisions > 0:
        "Je touche le paquet du dessus et le plastique fait du bruit. Je retire ma main. C'est pas comme si quelqu'un pouvait l'entendre d'où il est."
        menu:
            "Manger un des petits paquets.":
                $ devoures_provisions -= 1
                "Je mange assis sur le lit. J'avais posé une bouchée sur le bord du sachet pour la garder. Je la reprends en me levant pour jeter l'emballage."
            "Ranger le sac pour demain.":
                "Je range le sac derrière mes affaires. Le tiroir résiste et je le rouvre aussitôt. J'avais coincé un coin de plastique. Je le repousse du doigt, sans sortir le paquet."
    else:
        "Le tiroir est vide à l'endroit où j'avais mis le sac. Je l'ai pourtant vu partir, le sac. Je referme avant de penser à autre chose."
    $ current_period = "Nuit"
    "Dans le couloir, quelqu'un s'arrête devant une porte. J'attends qu'il frappe. Quand j'entends de nouveau ses pas, je retire la main de ma poche."
    call devoures_day_end(17) from _call_devoures_day_end_j17
    jump devoures_j18

label _devoures_j17_lysa_couloir:
    $ devoures_j17_lysa_seen = True
    scene expression Image(corridor_background("dortoir")) at adaptive_fullscreen
    $ showGroup([("noam","neutre",.31),("lysa","blase",.69)], instant=True)
    lysa blase "Tu vas en bas ? J'ai croisé quelqu'un qui m'a demandé si Nyra avait annulé la collecte. Il a pris « personne est venu » pour « c'est annulé »."
    noam reflexion "Et toi, tu crois que c'est annulé ?"
    lysa neutre "Non. Je crois qu'il attend de voir si un autre descendra avant lui. J'ai failli lui dire de descendre lui-même et puis je me suis entendue."
    noam neutre "Tu viens avec moi ?"
    lysa blase "Pas tout de suite. Je m'étais promis de faire un tour sans parler du Conclave. Ça a duré jusqu'à ta porte."
    $ hideGroup()
    return
