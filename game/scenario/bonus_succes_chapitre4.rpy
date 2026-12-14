# Scènes bonus indépendantes, sans modification de route.

label bonus_succes022:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — UN PEU D'AIR{/size}"
    $ kd_music_cue(audio.music_comedy_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("elias", "neutre", 0.27), ("kael", "neutre", 0.73)])
    elias "Avant que tu dises quoi que ce soit, ça fonctionne."
    kael "Qu'est-ce que tu as accroché à ce ventilateur ?"
    elias "Un petit moteur. Celui d'un appareil qui ne sert plus. J'ai vérifié, il n'y a pas de risque."
    kael "Et le carton autour ?"
    elias "C'est pour orienter le flux vers mon visage. Sinon ça me souffle dans le cou et ça me chatouille."
    kael "Tu as utilisé les intercalaires des archives ?"
    elias "Non ! Enfin, Tomas m'a dit que je pouvais prendre ceux qui étaient abîmés."
    kael "Il t'a vu les découper ?"
    elias "Non, pourquoi ?"
    kael "Parce que je viens de reconnaître son écriture sur celui du dessus."
    elias "Ah."
    kael "Débranche-moi ça. On va lui rendre ses affaires avant qu'il les cherche."
    elias "Attends, viens juste devant. Tu vas comprendre pourquoi je veux le garder."
    kael "... D'accord. Deux minutes."
    elias "Hein que c'est agréable ?"
    kael "Deux minutes, Elias."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes023:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — À TON TOUR{/size}"
    $ kd_music_cue(audio.music_suspicion, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("noam", "neutre", 0.17), ("mara", "neutre", 0.52), ("lysa", "neutre", 0.87)])
    mara "Bon, monsieur l'enquêteur. Et toi, t'étais où ?"
    noam "J'ai passé la matinée à vérifier la clim avec Elias. Tu le sais, je vous l'ai dit."
    mara "Et avant ?"
    noam "Dans ma chambre, puis à la cafétéria."
    lysa "À quelle heure exactement ?"
    noam "J'en sais rien. J'ai pris mon petit-déjeuner comme tout le monde !"
    mara "Qu'est-ce que t'as mangé ?"
    noam "Du pain. Pourquoi ?"
    lysa "Mara, il faut lui demander s'il était grillé. Sinon ça ne prouve rien."
    noam "Vous êtes sérieuses ?"
    mara "C'est toi qui as commencé à poser des questions. Allez, quelle confiture ?"
    noam "Je crois que j'ai même pas pris de confiture."
    lysa "Ah, ça, c'est suspect. Qui refuse de la confiture quand il fait aussi chaud ?"
    noam "Quelqu'un qui a soif, peut-être ?"
    mara "D'accord. On le laisse partir."
    lysa "Pour l'instant."
    noam "Je vous déteste."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes024:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — UNE NUIT TRANQUILLE{/size}"
    $ kd_music_cue(audio.music_friendship_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("iris", "neutre", 0.27), ("noam", "neutre", 0.73)])
    iris "Tu bois du café avant d'aller te coucher ?"
    noam "Pas toujours. Mais il y a des jours où je passe à la cafétéria assez tard."
    iris "Et ta tablette, tu la gardes dans le lit ?"
    noam "Oui. J'aime bien lire un peu avant de dormir."
    iris "Tu lis quoi ?"
    noam "Les documents du Conclave, ces derniers temps. Des fois je commence un dossier et puis je me rends compte que je suis dessus depuis une heure."
    iris "Noam, tu vas finir par t'endormir avec un amendement sur le visage."
    noam "Ça m'est presque arrivé."
    iris "Essaye de la poser sur le bureau ce soir. Tu peux aussi venir me chercher si tu ne te sens pas bien."
    noam "Même en pleine nuit ?"
    iris "Je préférerais que tu évites de frapper comme un malade à ma porte, mais oui."
    noam "Je voulais pas t'inquiéter avec ce que je t'ai raconté."
    iris "Bah, c'est raté. Mais je préfère le savoir."
    noam "D'accord."
    iris "Et arrête le café après le dîner, s'il te plaît."
    noam "... Même un petit ?"
    iris "Va te coucher."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes025:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LE CALENDRIER D'ELEN{/size}"
    $ kd_music_cue(audio.music_comedy_01, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("elen", "neutre", 0.27), ("tomas", "neutre", 0.73)])
    elen "Le jour où Mara a essayé de déplacer la table, c'était mardi ou mercredi ?"
    tomas "Ça dépend de quelle table tu parles. Celle de la cafétéria ?"
    elen "Oui, celle qu'on avait mise de travers pour pouvoir s'asseoir à quatre."
    tomas "Je dirais mercredi. Le jour d'avant, elle s'était disputée avec Ryn à propos des chaises."
    elen "Ah, mais je l'ai notée jeudi, cette dispute."
    tomas "Tu notes toutes leurs disputes ?"
    elen "Non ! J'essaye de tenir un journal de ce qu'on fait ici. Sauf que quand je le relis, on dirait qu'on passe notre temps à manger et à se disputer."
    tomas "Tu peux noter qu'on a visité les installations."
    elen "Déjà fait. J'ai même mis un petit dessin du gymnase."
    tomas "C'est un gymnase, ça ? Je pensais que c'était une machine à laver."
    elen "Mais c'est le tapis de course, regarde !"
    tomas "Ah oui. Maintenant que tu me le dis..."
    elen "Tu veux pas m'aider à faire un dessin de la station ?"
    tomas "D'accord, mais laisse-moi d'abord terminer le calendrier."
    elen "Oui, alors mercredi, on a mangé des pommes."
    tomas "Elen, on mange des pommes presque tous les jours."
    elen "C'est pour ça que je m'y retrouve plus !"
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes026:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — UNE ACTIVITÉ PALPITANTE{/size}"
    $ kd_music_cue(audio.music_kami, fadein=1.2, fadeout=0.6)
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Ah ! La cafétéria, quinze heures. Notre cher Tomas vient de s'asseoir avec sa tablette."
    kami "Il a ouvert un document. Il tourne une page. Il tourne une deuxième page."
    kami "Une troisième."
    kami "Quel suspense."
    kami "Passons à la salle de repos. Julian est debout devant le canapé depuis deux minutes. Il attend que quelqu'un se pousse, je suppose."
    kami "Oh, il a finalement décidé de s'asseoir ailleurs. Une décision politique courageuse."
    kami "Et à la maintenance... Elias est en train de chercher quelque chose."
    kami "Il vient de regarder dans le même tiroir pour la quatrième fois."
    kami "Je pourrais lui indiquer où il a posé son tournevis. Ce serait vraiment généreux de ma part."
    kami "Mais je veux savoir combien de temps il lui faudra pour regarder dans sa poche."
    kami "Ah, il l'a trouvé."
    kami "Bon. Il reste encore combien de minutes avant le prochain vote ?"
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes027:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — SERVICE DES RÉCLAMATIONS{/size}"
    $ kd_music_cue(audio.music_kami, fadein=1.2, fadeout=0.6)
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Bienvenue au service des réclamations du Conclave. Que puis-je faire pour vous aujourd'hui ?"
    noam "C'est nouveau, ça ?"
    kami "Tout à fait. Nous avons reçu plusieurs commentaires sur la qualité de notre accueil."
    noam "Et vous avez décidé de les prendre en compte ?"
    kami "Nous avons décidé de créer un service chargé de les recevoir. C'est déjà beaucoup de travail."
    noam "D'accord. Je voudrais avoir accès aux informations que je vous ai demandées."
    kami "Veuillez préciser si votre réclamation concerne l'hébergement, la restauration ou une difficulté relationnelle."
    noam "Aucune des trois. Ça concerne vos règles."
    kami "Ah, une difficulté relationnelle, alors."
    noam "Mais non ! Il y a pas une autre catégorie ?"
    kami "Je peux vous proposer « Autres ». Elle est très populaire."
    noam "Très bien. Autres."
    kami "Votre réclamation est enregistrée. Souhaitez-vous évaluer la qualité de notre service ?"
    noam "Non."
    kami "Une étoile ?"
    noam "Zéro !"
    kami "Malheureusement, il n'est pas possible de sélectionner zéro. Je vais considérer que vous êtes très satisfait."
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes028:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — UNE PORTE DE PLUS{/size}"
    $ kd_music_cue(audio.music_anxiety, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("noam", "neutre", 0.27), ("kael", "neutre", 0.73)])
    noam "Tu pourrais ajouter un verrou à ma porte ?"
    kael "Elle est déjà verrouillée automatiquement. Tu veux un verrou mécanique ?"
    noam "Quelque chose que je puisse voir. Comme ça, si quelqu'un ouvre la porte, je le saurai."
    kael "Je peux te montrer comment consulter le journal du lecteur biométrique."
    noam "Et si le journal ne fonctionne pas ?"
    kael "Alors tu auras un problème qui concerne potentiellement toutes les portes, pas seulement la tienne."
    noam "On peut mettre une petite cloche sur la poignée, sinon."
    kael "Une cloche ?"
    noam "Oui. Quelque chose qui fait du bruit quand on touche à la porte."
    kael "Tu veux vraiment entendre une cloche chaque fois que tu vas aux toilettes ?"
    noam "Non, sur la porte de sortie uniquement."
    kael "Attends, tu veux que je te fabrique un système d'alarme ou que je te prête une ficelle ?"
    noam "La ficelle, ça pourrait marcher."
    kael "Je vais te prêter de la ficelle."
    noam "Merci. Et si t'as une cloche..."
    kael "Je n'ai pas de cloche, Noam."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes029:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LE DROIT DE S'ASSEOIR{/size}"
    $ kd_music_cue(audio.music_comedy_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("lysa", "neutre", 0.27), ("julian", "neutre", 0.73)])
    julian "Tu sais très bien que je m'assois toujours à cette place."
    lysa "Et moi, je suis arrivée avant toi. Il reste six chaises, prends-en une."
    julian "C'est une question d'habitude, pas de disponibilité. Ça m'évite d'avoir à chercher où poser mes affaires chaque matin."
    lysa "Bah, pose-les sur une autre table. Je te promets que tu vas t'en remettre."
    julian "Si chacun décide de déplacer les habitudes des autres sans les prévenir, on perd énormément de temps à régler des problèmes inutiles."
    lysa "Ça fait déjà deux minutes que tu essayes de récupérer une chaise. Tu veux vraiment me parler de temps perdu ?"
    julian "Tu pourrais reconnaître que ma demande est raisonnable."
    lysa "Elle est raisonnable. Ma réponse aussi."
    julian "Très bien. Que proposes-tu pour éviter que ça se reproduise demain ?"
    lysa "Arrive plus tôt."
    julian "Je refuse de modifier mon emploi du temps pour une chaise."
    lysa "Alors viens t'asseoir à côté de moi. On va boire notre café, tu vas voir, c'est formidable."
    julian "... Je préfère la table du fond."
    lysa "Ah, finalement tu l'as trouvée tout seul."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
