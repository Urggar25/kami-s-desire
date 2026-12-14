# Scènes bonus indépendantes, sans modification de route.

label bonus_succes038:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — CONFIDENTIEL{/size}"
    $ kd_music_cue(audio.music_mystery_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("iris", "neutre", 0.27), ("sael", "neutre", 0.73)])
    iris "Ils ont noté une chute que j'ai faite il y a des années. Je me souviens même plus de la date."
    sael "Tu avais été soignée ?"
    iris "Oui, mais c'était rien ! J'avais glissé en descendant un escalier. Pourquoi ça figure encore là ?"
    sael "Pour conserver l'historique des soins, probablement."
    iris "Je sais à quoi sert un dossier médical, Sael. Ce que je veux savoir, c'est pourquoi je n'ai jamais pu choisir ce qu'on gardait de moi."
    sael "Tu aurais demandé de retirer cette chute ?"
    iris "Non. Mais j'aurais aimé avoir la possibilité de poser la question."
    sael "Je comprends."
    iris "Et puis la moitié des termes sont tellement vagues qu'on ne sait même pas ce qu'ils décrivent. Comment tu veux vérifier si quelqu'un a fait une erreur ?"
    sael "Il faudrait les dossiers d'origine."
    iris "Ouais. Et l'autorisation de les lire."
    sael "Tu veux qu'on cherche ensemble ?"
    iris "Pas les tiens. On commence par le mien, et tu me laisses choisir ce que je te montre."
    sael "Ça me paraît raisonnable."
    iris "Merci."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes039:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — UN ROBOT RÉCALCITRANT{/size}"
    $ kd_music_cue(audio.music_comedy_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("elias", "neutre", 0.27), ("kael", "neutre", 0.73)])
    elias "Je te jure qu'il faisait ce bruit quand je suis arrivé."
    kael "Quel bruit ?"
    elias "Un genre de clac. Attends, je vais essayer de le reproduire."
    kael "Ne secoue pas Goumi."
    elias "Je le secoue pas, je tourne juste son bras !"
    kael "Il n'a pas besoin de tourner davantage. Regarde la connexion, ici."
    elias "Ah, d'accord. C'est bizarre, elle bouge pas."
    kael "Parce qu'elle est fixée."
    elias "Non, je parle de la petite pièce derrière."
    kael "Elle est fixée aussi."
    elias "Bon, alors d'où vient le bruit ?"
    "Un petit déclic retentit derrière eux."
    kael "... Elias, sors le contenu de ta poche."
    elias "Quoi ?"
    kael "Ta poche."
    elias "Ah ! J'avais oublié que j'avais mis des vis dedans."
    kael "On vient de passer dix minutes à chercher un bruit qui venait de toi."
    elias "Bah, au moins, on sait que Goumi fonctionne."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes040:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — UN PASSAGE UN PEU ÉTROIT{/size}"
    $ kd_music_cue(audio.music_comedy_01, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("mara", "neutre", 0.27), ("noam", "neutre", 0.73)])
    mara "La prochaine fois qu'on descend là-dedans, tu passes devant."
    noam "Pourquoi moi ?"
    mara "Parce que si je passe et que tu te coinces derrière, je vais devoir revenir te chercher."
    noam "J'ai pas été coincé ! C'est ma manche qui s'est accrochée."
    mara "Oui, et ta manche fait partie de toi, jusqu'à preuve du contraire."
    noam "Tu veux que je vienne en débardeur la prochaine fois ?"
    mara "Je veux surtout que tu arrêtes de mettre tes coudes partout. Tu peux avancer en les gardant un peu plus près du corps."
    noam "C'est facile à dire. J'arrive à peine à bouger mes jambes dans certains passages."
    mara "Attends, mets-toi par terre."
    noam "Ici ?"
    mara "Oui, montre-moi comment tu rampes."
    noam "Non ! Il y a des gens qui passent !"
    mara "Alors tu vas continuer à t'accrocher."
    noam "... On peut aller au gymnase ?"
    mara "Ah, tu vois. On va finir par faire quelque chose de toi."
    noam "Mais tu racontes ça à personne."
    mara "Promis. Sauf si c'est vraiment drôle."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes041:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — UNE CONVERSATION ORDINAIRE{/size}"
    $ kd_music_cue(audio.music_friendship_01, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("mara", "neutre", 0.27), ("noam", "neutre", 0.73)])
    mara "T'as pris les deux derniers morceaux de pain ?"
    noam "Non, celui-là est pour toi. Je pensais que tu allais revenir."
    mara "Ah. Merci."
    noam "Ça t'arrive de dire merci sans avoir l'air surprise ?"
    mara "Ça dépend. Ça t'arrive de faire quelque chose d'utile sans qu'on te le demande ?"
    noam "Je viens de te garder du pain."
    mara "Et je viens de te remercier. On progresse tous les deux."
    noam "T'as toujours été comme ça avec les gens ?"
    mara "Comme quoi ?"
    noam "Tu vois très bien."
    mara "Bah, non. Explique."
    noam "Toujours à chercher la petite phrase qui va énerver quelqu'un."
    mara "Si ça peut te rassurer, je fais beaucoup plus attention avec toi qu'avec certains autres."
    noam "... Je sais pas si c'est censé me faire plaisir."
    mara "Prends-le comme tu veux. Et passe-moi le sel."
    noam "Tiens."
    mara "Merci."
    noam "Ah ! Deux fois dans la même journée !"
    mara "Profite, ça va pas durer."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes042:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — DERRIÈRE LA CLOISON{/size}"
    scene black
    "La lumière n'atteint pas le fond du conduit."
    play sound "audio/sfx_duct_scrape.wav" volume 0.3
    "Un bruit résonne dans la tôle, puis un deuxième, plus éloigné."
    play sound "audio/sfx_door.mp3" volume 0.18
    "Quelqu'un vient de fermer une porte dans une pièce voisine. Des voix traversent les parois, trop faibles pour qu'on puisse distinguer les mots."
    "Une ombre passe devant les lamelles de la grille."
    "Les voix se rapprochent. L'une d'elles éclate de rire."
    "Le bruit cesse presque aussitôt."
    play sound "audio/sfx_metal_creak.mp3" volume 0.2
    "De l'autre côté de la cloison, une main se pose sur le métal."
    "Personne ne parle."
    "Les pas reprennent. Ils s'éloignent lentement."
    "Il faut encore attendre."
    play sound "audio/sfx_duct_scrape.wav" volume 0.38
    "Quand le couloir redevient silencieux, un léger frottement se fait entendre à l'intérieur du conduit."
    "Puis plus rien."
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes043:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — UN COMBAT AMICAL{/size}"
    $ kd_music_cue(audio.music_comedy_01, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("iris", "neutre", 0.27), ("ryn", "neutre", 0.73)])
    ryn "Tu peux faire ça un peu plus vite, si tu veux. Je suis prêt."
    iris "Je te rappelle qu'on s'entraîne. Tu vas pas essayer de me renverser pour prouver un truc."
    ryn "Je sais. J'ai déjà fait ce genre d'exercice."
    iris "Alors arrête de baisser les mains chaque fois que tu parles."
    ryn "C'est parce que je te parle !"
    iris "Justement."
    ryn "... D'accord. On reprend ?"
    iris "Oui. Et essaye de respirer normalement, tu vas te fatiguer tout seul."
    ryn "Tu donnes des conseils comme si j'étais ton patient."
    iris "C'est une mauvaise habitude."
    ryn "Bah, c'est pas plus mal. Au moins, si je me fais mal, y a quelqu'un pour s'occuper de moi."
    iris "Si tu te fais mal parce que tu n'écoutes pas mes consignes, je te laisse mettre ta poche de glace tout seul."
    ryn "Ça marche."
    iris "Bon. Remonte les mains."
    ryn "Oui, oui."
    iris "Les deux, Ryn !"
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes044:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — AVANT LE PREMIER PATIENT{/size}"
    $ kd_music_cue(audio.music_daily_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("iris", "neutre", 0.27), ("sael", "neutre", 0.73)])
    iris "Tu as déplacé les compresses ?"
    sael "Je les ai mises dans le tiroir du haut. Elles étaient mélangées avec les bandages."
    iris "D'accord, mais préviens-moi, parce que quand j'ai besoin de quelque chose, je veux pouvoir le trouver sans regarder."
    sael "On peut mettre des étiquettes."
    iris "C'est pas idiot. T'as une feuille ?"
    sael "Dans ma poche. Il me faut juste un stylo."
    iris "Il y en a trois sur le bureau. Enfin, il y en avait trois hier."
    sael "Il en reste un."
    iris "Évidemment."
    sael "On commence par les compresses, alors. Après, les pansements et les gants."
    iris "Et les trucs qu'on utilise rarement, on les met plus bas. Ça laissera de la place."
    sael "Tu as déjà travaillé avec une autre personne dans une infirmerie ?"
    iris "Oui. Le plus difficile, c'est quand chacun range selon sa propre logique."
    sael "Alors on fait une logique commune."
    iris "Ça me va. Mais si Elias vient emprunter notre dernier stylo, tu le vires."
    sael "Je lui demanderai de le rapporter."
    iris "... Ça aussi, ça me va."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes045:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LE BÉNÉFICE DU DOUTE{/size}"
    $ kd_music_cue(audio.music_suspicion, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("lysa", "neutre", 0.27), ("sael", "neutre", 0.73)])
    sael "Tu crois qu'il nous a dit tout ce qu'il savait ?"
    lysa "Non. Je crois surtout qu'il ne sait pas lui-même ce qu'il doit nous raconter."
    sael "C'est possible. Mais ça ne suffit pas pour l'innocenter."
    lysa "Je n'ai pas dit qu'il était innocent. Je dis qu'on a un problème si on commence à traiter chaque incohérence comme une preuve."
    sael "Et si on laisse passer quelque chose d'important ?"
    lysa "Alors on vérifie ce qu'on peut vérifier. On va pas inventer le reste parce qu'on a peur."
    sael "Il y a des choses qu'il aurait pu nous dire plus tôt."
    lysa "Oui. J'aurais préféré qu'il le fasse, moi aussi."
    sael "Tu lui fais encore confiance ?"
    lysa "... Je sais pas. Pas comme avant, en tout cas. Mais je veux bien l'écouter."
    sael "Je suis d'accord pour l'écouter."
    lysa "Alors on commence par ça."
    sael "Et on note précisément ce qu'il nous dit."
    lysa "Ça, c'est bien toi. T'as de quoi écrire ?"
    sael "Oui."
    lysa "Passe-moi une feuille. Je vais prendre mes propres notes."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
