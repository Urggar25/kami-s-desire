label devoures_j16:
    $ current_day = 16
    $ day_id = 16
    $ roadmap_set_current("day_devoures_16")
    $ cafeteria_food_level = "low"
    $ current_period = "Matin"
    $ devoures_provisions = 4 if j15_vote_shared_provisions else 6
    $ devoures_reported_provisions = False
    scene bg_chambre at adaptive_fullscreen with fade
    play music audio.music_daily_01 fadein 1.0 if_changed
    "Nyra m'a envoyé l'heure de l'inventaire pendant que je dormais. J'ai neuf minutes. J'en passe deux à essayer de retrouver la chaussette que j'ai jetée au pied du lit."
    "Elle n'est pas là. J'en prends une autre, puis j'ouvre le sac sur le bureau."
    if j15_vote_shared_provisions:
        "Il reste quatre petits paquets. Iris et moi en avons ouvert un chacun hier soir. Elle avait lu la liste d'ingrédients à voix haute jusqu'à ce que j'arrête de lui parler du vote."
    else:
        "Il y en a six. Hier, j'ai dit à Iris que je voulais les garder pour plus tard. J'avais faim quand elle est partie et j'ai quand même laissé le sac fermé."
    "À l'intérieur de chaque paquet, il y a de quoi grignoter. Pas de quoi faire un repas. Je les range dans le tiroir, sans le fermer à clé."
    scene bg_devoures_stockage at adaptive_fullscreen with dissolve
    play devoures_ambience "audio/sfx_clim.mp3" loop volume .10 fadein .5
    $ showGroup([("nyra", "raison", .27), ("noam", "fatigue", .69)], instant=True)
    "Je reconnais les bouteilles de produit ménager, les boîtes de pièces et le bac des étiquettes. Il y a de grands espaces vides à la place des colis alimentaires."
    nyra raison "Tiens-moi ça dans l'autre sens. Les étiquettes vers moi."
    noam surpris "Bonjour à toi aussi. Tu t'es levée à quelle heure ?"
    nyra neutre "Il y a pas longtemps. J'ai commencé hier soir."
    "Elle me donne la tablette. À côté du nombre de cartons, elle a dessiné trois petites cases avec son doigt. Deux sont déjà barrées."
    nyra raison "J'ai retourné les deux premières étagères. Je voudrais que tu regardes la troisième sans lire ce que j'ai marqué. Si je me suis trompée, ça m'arrange."
    noam reflexion "Et là, je compte quoi ? Les paquets fermés ou les bacs ? Parce que le bac tout en haut a encore du poids."
    nyra raison "Ouvre-le. J'ai laissé les bacs vides en place pour pas perdre les références."
    "Je tire le bac vers moi. Il résiste. Je le soulève carrément et le poids me rassure : c'est lourd pour du carton vide."
    play sound "audio/sfx_metal_clank.mp3" volume .24
    "Quelque chose glisse au fond et tape contre la paroi. Une grille. Elle est presque aussi lourde que le bac."
    stop music fadeout .35
    $ wide_shot(t=.12)
    nyra inquiet "Noam ?"
    "Je retourne le bac juste assez pour qu'elle puisse voir dedans. Elle baisse sa tablette."
    pause .5
    noam fatigue "Rien. Attends. Laisse-moi finir avant d'écrire. Sur le bas, un bac ouvert, et douze sachets."
    nyra raison "Sépare-les. Si t'en vois un qui fuit, pose-le à part. Je ne veux pas compter un truc que personne pourra manger."
    noam reflexion "Ils sont bons. Petits, mais bons. La caisse que j'ai vue passer avant-hier faisait facilement trois fois cette taille."
    nyra reflexion "Remets les sachets dans le bac. Attends. Laisse-les étalés, je vais prendre une photo."
    "Elle écarte mon pouce du cadre. On se penche tous les deux sur la photo. C'est plus facile de compter sur l'établi."
    nyra raison "Il y avait plusieurs caisses comme celle que tu as vue. On les a rangées ici. Goumi ?"
    "La voix de Goumi nous répond depuis le module de stockage."
    goumi vide "Dernière livraison : jour quatorze. Lot réceptionné intégralement. Contenu prévu pour douze représentants jusqu'au prochain ravitaillement."
    noam surpris "Tu peux me dire combien il restait hier matin ? Pas combien il devait rester. Le dernier nombre que t'as vu."
    goumi vide "Je peux confirmer les quantités d'entrée. Les retraits individuels n'ont pas fait l'objet d'un pointage complet. Le relevé actuel est très inférieur à la quantité attendue."
    nyra raison "Donc complet à l'arrivée, et douze portions maintenant. Très bien. Je voulais surtout un deuxième décompte."
    noam inquiet "Ça nous mène à ce soir si on ne les mange pas à midi. Le prochain, c'est bien le vingt-et-un ?"
    nyra raison "C'est la date publiée. J'aimerais entendre Elias avant de raconter le reste aux autres. S'il y a eu un transfert, il verra peut-être où."
    "Elias arrive avec un rouleau de ruban, un tournevis et une tasse. Il nous voit regarder la tasse."
    $ showGroup([("nyra", "raison", .2), ("elias", "surpris", .5), ("noam", "neutre", .8)], instant=True)
    elias surpris "C'est de l'eau. J'ai pas trouvé de verre."
    noam neutre "On n'a rien dit."
    elias reflexion "Vous avez fait la même tête tous les deux. Bon, montre-moi le lot. S'il y a une erreur de numéro, c'est le même identifiant sur l'étiquette et dans le journal. Faut pas chercher par le nom du produit."
    "Il s'accroupit près du lecteur. Après deux essais, il le dévisse pour pouvoir lire le numéro qui est écrit dessous."
    elias reflexion "OK, celui-là fonctionne. Si je prends un sachet, ça détecte pas que je l'ai pris. Ça a jamais été fait pour ça. Tu peux être passé dix fois devant sans que ça note rien, tant que t'ouvres pas une caisse scellée."
    nyra raison "Le journal dit que des caisses ont quitté le stockage ?"
    elias raison "Non. Mais je te dis qu'il peut pas. On a rentré un lot, et après on s'en sert. C'est comme à l'atelier. Si tu veux savoir qui a pris des rondelles, tu poses pas la question au carton."
    noam inquiet "Et si la température a monté ? Des gens auraient pu jeter ce qui s'était abîmé sans prévenir."
    elias reflexion "Je peux vérifier. Mais s'il avait fallu jeter tout ça, il y aurait des emballages. Ou au moins quelqu'un qui le saurait. Je regarde quand même, d'accord ?"
    "Elias se glisse sous la tablette du bas. Les vis roulent un peu sur la tôle à chaque fois qu'il change de position."
    menu:
        "Lui demander ce que le journal permet d'écarter.":
            noam reflexion "Si je te donne la tablette, tu peux me montrer ce que ça donne quand il manque une caisse à l'arrivée ? On est sûrs qu'il sait ce qui est arrivé et pas juste ce qu'on a signé ?"
            elias raison "Ça, oui. Les caisses avaient toutes un identifiant. Regarde : je masque la troisième ici... tu vois la ligne orange ? Avec une de moins, ça se voit direct. Maintenant je la remets, sinon Nyra va me tuer."
            nyra neutre "Je te tuerai si tu perds une des vis."
        "L'aider à remettre le lecteur en place.":
            "Je tends la tablette à Nyra et ramasse les deux vis. Elias garde le coude en l'air, le câble coincé entre deux doigts."
            elias raison "La courte. Non, attends, elles sont pareilles quand tu les mets dans ce sens. Celle qui a la marque sur la tête, tiens."
            "Il finit par choisir l'autre et je lui passe quand même celle qu'il tient déjà. Ni lui ni moi ne trouvons quoi dire après ça."
    "Je reprends la tablette pour lui montrer le numéro du dernier relevé. Il me demande de la monter. Je la monte du mauvais côté et cogne son coude."
    elias agace "Aïe. C'est bon, j'ai vu. Toujours le même numéro. J'aimerais bien te dire qu'on a juste lu le mauvais écran, mais là je vois pas."
    nyra raison "On garde les douze. Je veux une distribution, pas une table en libre-service. Personne n'a pris de faute pour l'instant, on ne sait rien."
    menu:
        "Dire à Nyra qu'il reste des provisions dans ta chambre.":
            $ devoures_reported_provisions = True
            noam inquiet "Il y a aussi un sac dans mon tiroir. Quelqu'un l'a posé devant ma porte hier. C'est des petits paquets. Je ne sais pas qui l'a laissé."
            nyra reflexion "Tu m'en parles parce que tu penses que ça vient d'ici ?"
            noam raison "Parce que je ne veux pas qu'on me demande demain pourquoi j'ai pas dit qu'il y avait autre chose."
            nyra raison "Je note que tu me l'as dit. Je ne vais pas l'écrire au tableau tant qu'on n'a pas identifié le sac. Sinon, cet après-midi, quelqu'un va débarquer dans ta chambre pour compter tes affaires."
        "Attendre de savoir d'où vient le sac.":
            "J'ouvre la bouche et je la referme. Je ne sais même pas si les paquets viennent de ce stock. Je voudrais vérifier avant de donner un nom de plus aux autres."
            noam raison "D'accord. On annonce les quantités publiques, pas de suppositions."
    $ hideGroup()
    $ current_period = "Après-midi"
    stop devoures_ambience fadeout .4
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    $ showGroup([("nyra", "raison", .13), ("ryn", "agace", .31), ("elen", "inquiet", .48), ("sael", "neutre", .65), ("noam", "neutre", .83)], instant=True)
    nyra raison "J'ai douze sachets. Ceux qui ne sont pas là en auront un à leur nom. Si vous voulez manger tout de suite, mangez. Si vous attendez ce soir, gardez-le avec vous. Il n'y aura pas de deuxième service."
    ryn agace "Pourquoi tu l'annonces comme si t'avais décidé de changer l'horaire ? Y en a combien pour demain ?"
    nyra raison "Aucun dans le stock que nous venons de vérifier."
    $ wide_shot(t=.12)
    pause .65
    elen inquiet "Euh, si on les ouvre tous... On peut faire des parts différentes ? Ma portion, j'en ai pas besoin d'autant. Je peux la couper."
    sael raison "Tu prends ta portion. Si tu veux en passer à quelqu'un, tu lui en parles après. Ne commence pas à expliquer devant tout le monde que toi, tu as moins faim."
    ryn agace "Chez nous ça se fait. On met une ration au milieu, trois personnes tapent dedans. Sauf que la ration d'après, on sait pas si elle sera là. C'est ça que je veux entendre, moi. On attend six jours avec quoi ?"
    noam raison "Cinq jours. La date n'a pas changé. On a confirmé qu'il manque des quantités, pas trouvé pourquoi. Si quelqu'un sait où on range autre chose, c'est le moment."
    elen reflexion "Il y avait des épices sous le comptoir. Ça compte pas, je sais. Mais j'ai cherché de mon côté et c'est tout ce que j'ai trouvé avec les tasses."
    sael neutre "Garde-les. Si on a de la nourriture mercredi, ça nous évitera de la manger nature."
    "Elen compte les sachets en les faisant glisser sur le bord du comptoir. Elle compte le dernier deux fois. Quand elle s'en aperçoit, elle reprend depuis le début."
    "Sael relève la tête. Elen a laissé un sachet sans nom devant elle, alors elle le pousse vers Ryn."
    ryn agace "Je l'ai pas réclamé, celui-là."
    elen surpris "Non, je sais. C'est pour que tu voies où je mets ton nom."
    "Il retire sa main. Son sachet est revenu à l'endroit exact où il était. Rien n'a changé, mais Elen le regarde pour savoir si elle a le droit de continuer à écrire."
    call cutin("ryn") from _call_devoures_j16_ryn_distribution
    ryn colere "Mets-le, ton nom. Le mien, pardon. Sur celui-là. Si demain il en manque un, je veux pas que vous disiez que c'était moi juste parce que j'ai ouvert ma gueule."
    call reactions([("nyra", "inquiet"), ("sael", "reflexion"), ("elen", "inquiet")]) from _call_devoures_j16_reactions
    nyra raison "Personne n'a dit ton nom. Je mets le nom de tout le monde, et tu as raison de demander ce qu'on fait d'ici là. Je n'ai pas la réponse."
    "Je prends ma portion. Un peu plus loin, Sael cherche comment ouvrir la sienne sans la déchirer. Elle tire par les coins et m'aperçoit avec les dents sur mon paquet."
    sael neutre "Attends, t'as trouvé l'encoche ?"
    noam neutre "Non, j'ai trouvé mes dents."
    "Elle me tend le sien. Quand je le lui rends, je m'aperçois que j'ai ouvert les deux, que j'ai déjà mangé le mien et que je n'ai toujours pas tiré ma chaise."
    $ hideGroup()
    $ current_period = "Soir"
    scene bg_chambre at adaptive_fullscreen with dissolve
    stop music fadeout 1.5
    "Je retrouve Iris sur le pas de ma porte, avec une bouteille d'eau et sa tablette sous le bras. Elle a sa portion avec elle, pliée en deux mais encore fermée."
    $ showGroup([("iris", "fatigue", .32), ("noam", "neutre", .69)], instant=True)
    iris fatigue "T'as une chaise ? Une qui ne penche pas, si possible. La mienne vient de me faire perdre vingt minutes parce que je croyais que c'était le sol."
    noam surpris "T'as marché jusque-là pour me dire ça ? Assieds-toi sur le lit."
    iris agace "Pour ça et pour te demander ce que Goumi avait exactement comme chiffres. Je voudrais savoir si on a au moins les données d'entrée du système. Nyra m'a répondu 'demain' et m'a envoyé un tableau vide."
    noam reflexion "Entrées confirmées, retraits pas comptés. Elias dit qu'on aurait dû les noter nous-mêmes. Attends, t'as pas mangé ?"
    iris fatigue "J'allais le faire. Ton obsession pour ce que j'ai dans la main, c'est nouveau ?"
    "Elle boit. Au bout d'une gorgée, ses doigts lâchent le bouchon. Il roule quelque part sous mon bureau."
    $ close_up("iris", t=.10)
    pause .55
    "Elle ne tourne pas la tête. Je retiens la bouteille juste avant qu'elle glisse de sa main."
    $ release_cam(t=.16)
    noam inquiet "Iris ?"
    iris agace "J'ai mal au ventre, c'est tout. Depuis ce matin. Donne-moi une seconde et arrête de me regarder comme ça."
    if j15_vote_shared_provisions:
        noam inquiet "Tu crois que c'est ce qu'on a mangé hier ?"
        iris reflexion "Toi, t'as mal ? Non ? Alors ne décide pas que c'est ça parce que c'est la première chose à laquelle tu penses."
    else:
        noam inquiet "T'as pu prendre quelque chose après être partie hier ?"
        iris fatigue "Oui. Je suis passée à la cafétéria. J'ai oublié de regarder l'heure, je saurais pas te dire qui était là."
    "Je lui donne un verre propre. Elle n'en veut pas d'abord. Quand je le pose sur la table sans insister, elle le rapproche d'elle."
    iris fatigue "Le tableau de Nyra, là. Regarde le nom du fichier. Elle m'a envoyé un modèle qu'elle utilise pour les relevés de matériel. Il y a une colonne 'moteurs'."
    noam sourire "On pourrait en manger un, pour voir. Je suis pas sûr qu'Elias nous laisse faire."
    iris sourire "Tu prends le premier. De préférence celui de la chaise."
    "Elle rit, puis met une main sur son ventre. Le rire s'arrête vite. Elle ne s'en va pas tout de suite. On reste assis sans ouvrir le fichier."
    $ hideGroup()
    $ current_period = "Nuit"
    "Après son départ, je rouvre le tiroir pour en sortir mes affaires. Je n'ai plus envie de savoir qui a laissé le sac. J'ai envie de savoir combien de temps je peux le garder."
    call devoures_day_end(16) from _call_devoures_day_end_j16
    jump devoures_j17
    # Durée estimée : 6 à 8 minutes.
