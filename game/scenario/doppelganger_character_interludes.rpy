# Scènes secondaires de caractérisation — route des doubles.
# Chaque label revient à son appelant. Les scènes ne modifient aucun état d'enquête.

label KD_EXTRA_J8_JULIAN:
    $ kd_secondary_music_begin()
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    $ kd_music_cue(audio.music_comedy_02, fadein=1.0, fadeout=0.7)
    $ showGroup([("julian", "sourire", 0.35), ("noam", "neutre", 0.65)])
    "Julian est seul près du comptoir. Il salue une rangée de chaises vides avec une révérence exagérée."
    julian sourire "Chers concitoyens, merci d'être venus aussi nombreux."
    noam taquin "Il y a une chaise qui a l'air émue, au fond."
    julian rire "Enfin un public attentif ! Tu veux prendre sa place ?"
    noam sourire "Tu répètes quoi, exactement ?"
    julian "Mon discours de retour. Quand on aura quitté cette station, il faudra bien que quelqu'un remercie l'humanité pour son soutien."
    noam "Je pense surtout que l'humanité voudra savoir si les votes ont servi à quelque chose."
    julian sourire "On peut répondre à une question sérieuse avec un très beau discours."
    "Il s'incline devant son public imaginaire, puis redresse une chaise dont le dossier est de travers."
    julian hesitation "Tu crois qu'ils retiendront nos noms ?"
    noam reflexion "Pas les douze, probablement. Ça fait du monde."
    julian "Oui. C'est ce que je me disais."
    "Il reprend aussitôt son sourire de scène."
    julian taquin "Bon, je vais devoir accomplir un exploit. Un exploit sans décès, si possible. Ce serait mauvais pour la suite de ma carrière."
    noam taquin "Commence par obtenir les applaudissements de la chaise."
    julian rire "Elle est difficile, mais je sens que je progresse."
    $ hideGroup()
    $ kd_secondary_music_end()
    return
label KD_EXTRA_J13_LYSA:
    $ kd_secondary_music_begin()
    scene bg_observation at adaptive_fullscreen with dissolve
    $ kd_music_cue(audio.music_friendship_02, fadein=1.0, fadeout=0.7)
    $ showGroup([("lysa", "blase", 0.35), ("noam", "fatigue", 0.65)])
    "Lysa regarde la Terre derrière la vitre. Elle se retourne lorsque j'arrive."
    lysa blase "Oh, tiens. T'as perdu Iris ou Mara ?"
    noam reflexion "Pourquoi ?"
    lysa "Pour rien. Je les vois plus souvent avec toi que ton propre reflet."
    noam "Tu pourrais venir me parler, toi aussi."
    lysa taquin "Ah, carrément. Faut prendre rendez-vous, maintenant ?"
    "Elle sourit, mais ne détourne pas les yeux."
    lysa neutre "On est arrivés ensemble ici, tu te rappelles ? À l'époque, on avait au moins le temps de se raconter nos journées."
    noam fatigue "On en a vécu pas mal, depuis."
    lysa blase "J'avais remarqué. Ça explique peut-être pourquoi t'as l'air de dormir debout."
    noam "Je vais bien."
    lysa "Ouais. Ça aussi, tu le dis souvent."
    "Je cherche une réponse. Lysa se tourne de nouveau vers la vitre."
    lysa neutre "Quand t'en auras marre de faire semblant de tout gérer, tu sais où me trouver."
    noam sourire "À râler devant la Terre ?"
    lysa taquin "Exactement. C'est un travail à plein temps."
    $ hideGroup()
    $ kd_secondary_music_end()
    return
label KD_EXTRA_J16_NYRA:
    $ kd_secondary_music_begin()
    scene bg_stockage at adaptive_fullscreen
    $ kd_music_cue(audio.music_mystery_02, fadein=1.0, fadeout=0.7)
    $ showGroup([("nyra", "reflexion", 0.35), ("noam", "fatigue", 0.65)])
    "Nyra est penchée sur le terminal. Elle me fait signe de venir regarder."
    nyra raison "Regarde la colonne de droite. J'ai repris les registres de la livraison d'avant-hier : on est censés avoir de quoi tenir toute la semaine. Sauf que les quantités baissent beaucoup plus vite que prévu."
    noam fatigue "On est douze. C'est pas évident de prévoir exactement ce qu'on mange."
    nyra "Justement, Kami a noté nos habitudes alimentaires. Elle sait même combien de portions on prend d'habitude. Et les quantités livrées en tiennent compte."
    noam "Ah bon ?"
    nyra raison "Oui. Elle a prévu deux fois plus de nourriture pour Elen que pour chacun des autres."
    noam surpris "Deux fois ?!"
    nyra neutre "Deux fois. J'ai vérifié. Je ne sais pas comment elle fait, mais elle mange tout."
    "Nyra fait défiler les relevés. Elle revient deux fois sur la même ligne."
    nyra reflexion "Même en comptant les portions supplémentaires, je n'arrive pas à retrouver ce qui manque. Et ça ne correspond pas à un seul repas."
    noam inquiet "Quelqu'un pourrait garder des trucs dans sa chambre."
    nyra "Oui. Mais ça devrait apparaître dans les sorties. Je vais recompter les stocks moi-même."
    noam hesitation "Tu veux que je t'aide à compter ?"
    nyra raison "Non, ça ira. T'as l'air de tenir debout par miracle. Si tu vois quelqu'un repartir avec des provisions, dis-le-moi, mais ne va pas l'accuser."
    "Elle revient au terminal. Je repense au sac qu'on m'a laissé hier matin."
    noam fatigue "Au fait... on m'a déposé un sac de nourriture devant ma porte hier. Je sais pas qui."
    nyra surpris "Un sac entier ?"
    noam "Oui, de quoi tenir plusieurs jours."
    nyra reflexion "D'accord. Ça peut expliquer une partie des écarts. Je vais le noter. Si tu apprends qui te l'a apporté, préviens-moi."
    noam "Ouais."
    $ hideGroup()
    $ kd_secondary_music_end()
    return
label KD_EXTRA_J19_JULIAN:
    $ kd_secondary_music_begin()
    scene bg_repos at adaptive_fullscreen with dissolve
    $ kd_music_cue(audio.music_comedy_01, fadein=1.0, fadeout=0.7)
    $ showGroup([("julian", "rire", 0.35), ("noam", "neutre", 0.65)])
    $ kd_direct.begin("comedy", auto=False)
    $ kd_direct.two_shot("julian", "noam", duration=.32)
    "Julian s'est installé devant un miroir, une serviette sur les épaules comme une cape."
    julian rire "Ah ! Parfait. Je cherchais justement un spectateur."
    noam "Tu prépares ton discours ?"
    julian sourire "Mieux. Devine qui je suis."
    $ kd_direct.shot("medium", "julian", hold=0)
    "Il relève le menton et prend une voix appliquée."
    julian "Techniquement, si nous examinons la formulation de l'alinéa..."
    noam taquin "Tomas. Facile."
    "Julian laisse retomber ses épaules."
    julian "Super. Encore une idée géniale qui va nous exploser au visage."
    noam "Lysa."
    julian joie "Excellent. Dernier essai."
    "Il se redresse, tend la main pour réclamer le silence."
    julian "Attendez, on peut peut-être discuter avant de prendre une décision ?"
    noam sourire "Moi, évidemment."
    julian "Très bien. Maintenant la version récente."
    $ kd_direct.shot("medium", "julian", hold=0)
    "Son sourire disparaît. Il frappe sa paume du poing."
    julian colere "Vous allez finir par m'écouter, oui ?! Je suis pas fou !"
    $ kd_direct.profile("intimate")
    $ kd_direct.shot("reaction", "noam", hold=0)
    "Je ne ris plus. Julian baisse la main."
    julian hesitation "Quoi ? C'était pas ressemblant ?"
    noam desaccord "Arrête."
    julian inquiet "Noam, je plaisantais. Je fais ça avec tout le monde."
    noam fatigue "Je sais. C'est juste... arrête."
    $ kd_music_cue(audio.music_friendship_02, fadein=1.2, fadeout=0.6)
    "Julian retire lentement sa cape ridicule."
    julian neutre "D'accord. Désolé."
    $ kd_direct.end()
    $ cam_reset(t=0.0)
    $ hideGroup()
    $ kd_secondary_music_end()
    return
label KD_EXTRA_J20_ELEN:
    $ kd_secondary_music_begin()
    scene bg_infirmerie at adaptive_fullscreen with dissolve
    # Noam est attaché au lit : point de vue subjectif.
    $ kd_music_cue(audio.music_sadness, fadein=1.0, fadeout=0.7)
    $ showGroup([("elen", "inquiet", 0.55)])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.shot("medium", "elen", hold=0)
    play sound "audio/sfx_door.mp3" volume 0.22
    "La porte s'ouvre de nouveau. Elen entre avec deux gobelets, puis aperçoit les attaches à mes poignets."
    elen inquiet "Je... Je voulais apporter quelque chose à boire. Je savais pas qu'ils t'avaient laissé comme ça."
    noam fatigue "Pose ça là. Merci."
    "Elle dépose les gobelets sur la table roulante et cherche une place pour s'asseoir."
    elen sourire "On pourrait tous prendre un moment ensemble, demain. Un vrai petit-déjeuner, sans se disputer."
    noam "Tu crois vraiment que ça suffirait ?"
    elen "Je dis pas que ça réglerait tout."
    noam fatigue "Et si rien ne s'arrange ? Si on continue à se détester jusqu'au départ ?"
    elen inquiet "Noam..."
    noam "Je demande juste."
    $ kd_direct.shot("close", "elen", hold=0)
    "Elen regarde la porte, puis mes poignets."
    elen triste "Je sais très bien que ça peut mal finir."
    "Elle se rassied, les doigts serrés autour de son propre gobelet."
    elen triste "Mais si je commence à dire aux autres que ça va mal finir, qui va leur dire qu'on peut encore s'en sortir ?"
    noam fatigue "T'es pas obligée de porter ça toute seule."
    $ kd_direct.shot("medium", "elen", hold=0)
    elen sourire "Peut-être. En attendant, je peux au moins t'aider à boire."
    "Elle approche le gobelet de mes mains attachées, puis comprend que je ne peux pas le prendre."
    elen inquiet "Ah. Pardon."
    noam sourire "Tu peux me le tenir. Ça ira."
    "Elle m’aide à boire, reste encore quelques minutes, puis repart chercher les autres. La porte se referme et je me retrouve de nouveau seul."
    $ kd_direct.leave("elen", fast=True)
    $ kd_direct.end()
    $ cam_reset(t=0.0)
    $ hideGroup()
    $ kd_secondary_music_end()
    return
