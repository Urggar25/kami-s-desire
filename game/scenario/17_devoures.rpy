label devoures_j17:
    $ current_day = 17
    $ day_id = 17
    $ roadmap_set_current("day_devoures_17")
    $ cafeteria_food_level = "empty"
    $ current_period = "Matin"
    scene bg_chambre at adaptive_fullscreen with fade
    "Quelqu'un passe devant ma porte en chaussons. Une seconde personne le rattrape. Je les entends se demander s'ils ont rêvé l'annonce d'hier. Je reste allongé jusqu'à ce qu'ils s'éloignent."
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    $ showGroup([("mara", "agace", .14), ("ryn", "agace", .30), ("elen", "inquiet", .46), ("nyra", "raison", .64), ("noam", "fatigue", .82)], instant=True)
    "Elen a aligné des tasses sur le comptoir alors qu'il n'y a rien à servir dedans à part de l'eau. Mara prend celle qui a l'anse ébréchée."
    elen inquiet "Attends, pas celle-là. Je l'avais sortie pour la jeter."
    mara agace "Elle tient l'eau. J'en ai pas besoin pour décorer."
    elen reflexion "Oui mais si tu vas au lavabo, mets ton doigt de ce côté. C'est l'autre bord qui coupe. Je l'ai appris hier en essuyant."
    "Mara retourne la tasse. Elle passe le doigt sur le bord, juste à l'endroit qu'Elen lui a dit d'éviter."
    mara surpris "C'est pas l'anse, en fait ?"
    elen neutre "Si, aussi."
    "Mara repose la tasse. Ryn ne prend pas celle qu'Elen lui pousse."
    ryn colere "Le stockage est vide. J'ai vérifié les deux bacs au fond cette fois. Par contre quelqu'un a laissé un emballage dans la salle d'eau. On va continuer combien de temps à faire comme si les autres avaient rien planqué ?"
    call cutin("mara") from _call_devoures_j17_mara
    mara colere "Attends, Ryn. C'était le mien. J'ai mangé le sachet que Nyra m'a donné devant toi et j'ai jeté l'emballage en allant me laver. Tu veux aussi l'heure ?"
    ryn agace "Je savais pas que c'était le tien."
    mara raison "Non, tu savais rien, tellement peu que t'as rameuté tout le monde pour le dire. Vas-y, fouille la poubelle. Tu trouveras peut-être mon dentifrice aussi."
    elen reflexion "Y a des gens qui commencent déjà à regarder qui prend un verre. J'ai vu Julian poser le sien quand Sael est entrée. Il pensait qu'on allait lui demander ce qu'il buvait."
    nyra raison "Il n'y a pas de nourriture publique à prendre ce matin, ni une seule portion. Je viens du stockage. Ce que vous avez laissé dans vos chambres, je ne peux pas le compter à votre place."
    ryn colere "Ça t'intéresse pas d'essayer ?"
    nyra raison "M'intéresser et ouvrir les portes, c'est deux choses différentes. On peut en parler, mais personne ne commence à passer de chambre en chambre."
    "Ryn ouvre la bouche. Il attend que Nyra le regarde de nouveau."
    ryn raison "Même si on frappe et qu'on nous dit d'entrer ?"
    nyra raison "Si ton voisin t'invite, tu entres pour le voir. Pas pour regarder sous son matelas. J'ai besoin que tu m'aides au frigo, pas que tu fasses la tournée des portes."
    $ wide_shot(t=.12)
    noam reflexion "Le prochain arrivage, on sait au moins comment le distribuer ? Parce que si j'arrive après les autres et qu'il manque déjà une caisse, on sera exactement là où on en est."
    mara raison "Note les retraits. Juste le nom, l'heure, la part. Pas de colonne pour 'raison de manger', sinon je jette votre tableau."
    elen neutre "J'ai des cartes de jeu dans ma chambre. On pourrait en donner une à tout le monde, puis la récupérer quand la personne prend sa part. Ah non, attendez, y a des dames en double, j'ai mélangé deux jeux."
    nyra raison "On prendra du papier. Garde tes cartes."
    ryn raison "Et qui empêche quelqu'un d'ouvrir le frigo entre deux services ?"
    "C'est la première fois depuis que je suis entré qu'il pose une question sans élever la voix. Elen ne range plus les tasses."
    nyra raison "Elias regarde si on peut mettre un cadenas sans abîmer la porte. On ne décide rien pour les chambres. Pour le frigo, on met quelqu'un devant à l'ouverture, et la part de tout le monde reste la même."
    mara reflexion "On verra surtout qui tiendra le papier quand tu seras pas là."
    $ hideGroup()
    $ current_period = "Après-midi"
    scene bg_maintenance at adaptive_fullscreen with dissolve
    play music audio.music_comedy_02 fadein .8 if_changed
    $ showGroup([("elias", "reflexion", .27), ("noam", "neutre", .69)], instant=True)
    "Elias a étalé des morceaux de fer sur une serviette de bain. Il a essuyé le coin de l'établi tellement souvent qu'il s'est fabriqué un carré propre au milieu de la poussière."
    elias reflexion "J'ai un vieux verrou, là. J'ai testé le cylindre. Le truc qui m'embête, c'est de le faire tenir sur la poignée. Alors je lui fais un corps qui va autour, comme ça je perce rien."
    noam surpris "Tu veux fermer le frigo ou l'attacher au mur ?"
    elias surpris "Les deux plaques sont empruntées, je te les ai pas mises ensemble encore. C'est... Oui, ça va être gros. Si tu veux faire plus élégant, j'ai une boîte de trombones."
    "Je m'accoude à l'établi. Elias bouge un bout de fer. Je déplace mon coude pour l'aider et dérange exactement celui qu'il vient de remettre."
    elias agace "Ton bras. Euh, je veux dire... tu peux le mettre où tu veux sauf ici. J'ai marqué l'endroit au feutre mais ça s'enlève avec le coude, apparemment."
    "Il me tend deux pièces et retient la petite du bout de l'index quand je m'apprête à toutes les prendre."
    elias raison "Celle-là on la laisse. Elle fait le bruit qu'il faut, mais elle rentre pas complètement. J'ai failli la prendre moi-même au début."
    menu:
        "Aider Elias à essayer le montage.":
            noam reflexion "Dis-moi ce que je tiens. Je vais pas toucher à ce que tu viens d'aligner."
            elias raison "Tiens le corps, avec les deux mains. Voilà. Quand je tire, penche-le pas. Faut savoir si ça bloque à plat, sinon on va croire que ça marche et tu vas devoir te coucher par terre chaque fois que tu l'ouvres."
            "Elias me pousse sa petite feuille de contrôle. Il y a trois séries de repères qu'il a dessinées au feutre, sur le bord."
            elias raison "Tu me dis si c'est dans le bon ordre et je m'occupe de tester. C'est plus simple à deux, sinon j'arrête pas de regarder la même chose."
            call devoures_lock_calibration from _call_devoures_lock_calibration
            if _return:
                elias sourire "Les trois ? Attends, t'as été plus vite que moi. Bon. Ne sois pas fier, j'ai écrit les repères à l'envers au début."
                noam sourire "Je me disais bien qu'ils avaient l'air bizarres."
            else:
                elias neutre "Pas grave. Laisse la feuille près de moi, je vais refaire le contrôle."
                "Je la pose sous le bord de la serviette pour pas qu'elle tombe."
            "Il tire deux fois. La deuxième, une des pièces quitte la serviette et atterrit sous son pied. Il ne me demande pas d'essayer une troisième fois avant de l'avoir changée."
            elias sourire "Ça y est. Lâche maintenant. Mais pose-le, le lâche pas vraiment."
        "Préparer le comptage pendant qu'Elias termine.":
            noam raison "Finis de l'ajuster. Je vais mettre les noms au propre avant que quelqu'un nous ramène un classeur."
            "J'écris douze noms. Le mien est en premier parce que je l'ai tapé sans réfléchir. Je le redescends entre Nyra et Ryn. L'ordre n'a pas d'importance, sauf que quelqu'un va lui en donner."
            elias sourire "Relève la tête une seconde. Ça tient. Et j'avais raison : le gros a meilleur style. Regarde-le de loin, là."
    "Une fois fermé, le cadenas me prend presque toute la main. Elias reçoit un peu de poussière sur la joue en le soulevant et essaie de l'essuyer avec la manche qui en est pleine."
    noam sourire "Attends, bouge pas. Non, l'autre côté. Laisse tomber. On va dire que ça fait atelier."
    elias fatigue "Merci, hein. J'avais presque oublié qu'on avait un miroir en haut."
    "Il me fait signe d'arrêter de bouger la serviette. Il fait jouer la clé et se tait d'un coup, comme s'il avait entendu une chose qu'il attendait depuis une heure."
    stop music fadeout .5
    play sound "audio/sfx_metal_clank.mp3" volume .24
    pause .4
    $ close_up("elias", t=.11)
    elias sourire "Là, oui. T'as entendu ? Ça, c'est fermé."
    "Elle est petite, la clé. Il ouvre, ferme et me montre un point qui accroche un peu au passage."
    $ release_cam(t=.16)
    elias raison "Tu forces pas là. Si elle coince, tu remets le cadenas droit avec l'autre main. Attends que Nyra soit là pour la prendre."
    scene bg_devoures_cafeteria_table at adaptive_fullscreen with dissolve
    stop music fadeout 1.0
    $ showGroup([("nyra", "raison", .16), ("elias", "fatigue", .38), ("mara", "neutre", .57), ("noam", "reflexion", .79)], instant=True)
    play sound "audio/sfx_metal_clank.mp3" volume .38
    $ hideGroup()
    scene bg_devoures_cafeteria_locked at adaptive_fullscreen
    $ showGroup([("nyra", "raison", .16), ("elias", "fatigue", .38), ("mara", "neutre", .57), ("noam", "reflexion", .79)], instant=True)
    "Le cadenas produit un bruit sourd quand Elias l'accroche au frigo. Tout le monde s'arrête pour l'écouter, alors que le frigo est vide."
    nyra raison "Elias, combien de clés ?"
    elias raison "Une. J'ai récupéré le cylindre avec celle-là. Y a pas de double dans la boîte. S'il faut y toucher de nouveau, il faut que je le démonte."
    nyra raison "Alors Noam la prend. Il fera les ouvertures avec un témoin. Si on doit changer de personne, ça se décide devant tout le monde."
    call reactions([("noam", "surpris"), ("mara", "reflexion"), ("elias", "inquiet")]) from _call_devoures_j17_key_handoff
    noam surpris "Pourquoi moi ?"
    nyra raison "Tu as fait le relevé hier. Personne n'a contesté les quantités. Et je ne tiens pas à être à la fois celle qui dit quand on ouvre et celle qui tient la clé."
    mara reflexion "Je veux pouvoir dire non plus tard. Pas qu'on me ressorte que j'étais là et que j'ai rien dit."
    noam raison "Je veux pouvoir la rendre plus tard aussi. S'il y a un problème, tu me demandes pas de dormir devant le frigo."
    nyra raison "Non. Si tu veux la rendre, tu viens me voir et on fait le changement ici. Je te demande de ne pas la filer en douce à quelqu'un."
    "J'accepte. Elias la pose sur le bord du comptoir au lieu de me la mettre dans la main. Elle glisse et j'ai juste le temps de l'arrêter du bout du pouce."
    "Je veux remettre la chaise qu'on a déplacée pour dégager la porte."
    mara neutre "Laisse. On aura besoin de la place quand on ouvrira."
    "Elle pose sa tasse devant la chaise vide. C'est la même qu'elle avait reposée ce matin. Elle a tourné le bord abîmé vers le mur."
    $ hideGroup()
    $ current_period = "Soir"
    scene bg_chambre at adaptive_fullscreen with dissolve
    "Dans ma chambre, j'essaie la clé dans la poche de ma veste. Puis dans la petite poche de mon pantalon. Chaque fois que je m'assieds, je la sens quelque part."
    "J'ouvre le tiroir. Je peux manger un des paquets sans que personne le sache. Hier encore, j'aurais pas pensé à cette partie-là de la phrase."
    menu:
        "Manger un des petits paquets.":
            $ devoures_provisions -= 1
            "Je mange assis au bord du lit. Au début je prends mon temps. Les deux dernières bouchées, je les avale d'un coup, et je regrette de ne pas les avoir gardées."
        "Ranger le sac pour demain.":
            "Je repousse le sac au fond du tiroir. Un des sachets se coince. Je ferme quand même, puis je reviens pour le dégager sans le déchirer."
    $ current_period = "Nuit"
    "J'entends encore des pas avant de m'endormir. Cette fois, quand ils s'arrêtent, je mets la main sur ma poche."
    call devoures_day_end(17) from _call_devoures_day_end_j17
    jump devoures_j18
    # Durée estimée : 6 à 8 minutes.
