# Scènes bonus indépendantes : aucune variable de route modifiée.

label bonus_succes010:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — UNE QUESTION DE PLACE{/size}"
    $ kd_music_cue(audio.music_friendship_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("ryn", "neutre", 0.27), ("sael", "neutre", 0.73)])
    ryn "Tu crois vraiment qu'il a réussi à me faire changer d'avis ?"
    sael "Non, et je serais assez surpris que tu saches toi-même ce qui pourrait te faire changer d'avis."
    ryn "Je te parle de Noam. Tout à l'heure, j'étais à deux doigts de quitter la salle et puis il a commencé à me parler de ce qui se passerait chez nous si on ouvrait les frontières."
    sael "Tu l'as écouté, au moins."
    ryn "J'écoute les gens quand ils ont quelque chose à dire. C'est pas parce que Julian me prend pour un abruti que je suis obligé de lui donner raison."
    sael "Julian n'est pas là, Ryn."
    ryn "Tant mieux. Je peux finir mes phrases."
    sael "Tu pourrais essayer de lui parler comme tu viens de me parler, la prochaine fois."
    ryn "Ah, non, ça va. J'ai déjà fait suffisamment d'efforts aujourd'hui. Et puis pourquoi c'est toujours à moi de faire ça ?"
    sael "Parce que je suis en train de te le demander à toi. Si tu veux, j'irai lui poser la même question."
    ryn "Tu ferais ça ?"
    sael "Oui. Mais j'aimerais d'abord finir mon repas, si ça ne t'ennuie pas."
    ryn "... Tu vas manger tout ton pain ?"
    sael "Oui."
    ryn "D'accord. Je demandais juste."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes011:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LES AFFAIRES DE SAEL{/size}"
    $ kd_music_cue(audio.music_daily_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("noam", "neutre", 0.27), ("sael", "neutre", 0.73)])
    sael "Il te manque quelque chose dans ta chambre ?"
    noam "Non, pourquoi ?"
    sael "Tu as passé un certain temps à regarder mes affaires. Si tu as besoin d'un outil, je préfère que tu me le demandes."
    noam "Ah ! Non, c'est juste que j'ai pas vraiment l'habitude de voir tout ça dans une chambre. Chez moi, quand un meuble casse, on le signale et quelqu'un vient le remplacer."
    sael "Même si c'est seulement une charnière ?"
    noam "Bah, ça dépend. Je crois. J'ai jamais vraiment regardé comment ils faisaient."
    sael "Tiens, regarde cette boucle. Elle était cassée quand on me l'a donnée. J'ai récupéré un morceau de métal sur un vieux sac et je l'ai remplacée."
    noam "Ah ouais, on voit même pas la différence."
    sael "Si. Là, sur le côté."
    noam "Bon, faut vraiment avoir le nez dessus, quand même."
    sael "C'est le but."
    noam "Tu pourrais réparer la fermeture de ma veste ? Elle accroche depuis un moment et j'ai peur de tout arracher."
    sael "Apporte-la-moi demain. Et vide tes poches avant, s'il te plaît."
    noam "Pourquoi ?"
    sael "Parce que la dernière fois que j'ai rendu ce service à quelqu'un, j'ai retrouvé un morceau de fromage dans sa doublure."
    noam "... Je vais la vider."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes012:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LE GOBELET RÉGLEMENTAIRE{/size}"
    $ kd_music_cue(audio.music_comedy_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("kael", "neutre", 0.27), ("elias", "neutre", 0.73)])
    kael "J'ai quelque chose pour toi. C'est un gobelet avec un couvercle."
    elias "Oh, merci ! Je savais pas que t'avais pensé à moi en passant à la cafétéria."
    kael "Elias, il y a une raison pour laquelle je suis venu jusqu'ici te donner un gobelet."
    elias "Oui, oui, j'ai compris. Mais regarde, si je ferme le couvercle comme ça, je peux même pas boire."
    kael "C'est justement ce que je voudrais que tu fasses quand tu travailles près d'une console."
    elias "Ah. Je pensais que tu voulais que je boive sans en mettre partout."
    kael "Je veux que tu boives ailleurs. Le couvercle, c'est au cas où tu oublierais encore."
    elias "Tu sais, à force de me parler comme à un gamin, je vais finir par croire que tu m'en veux."
    kael "Je t'en veux un peu, oui. J'ai passé une bonne partie de la journée à réparer une porte qui fonctionnait très bien ce matin."
    elias "Je t'aurais aidé si tu m'avais laissé faire."
    kael "Tu peux m'aider maintenant. Va remplir ton gobelet et vérifie que le couvercle tient bien, au-dessus de l'évier."
    elias "D'accord. Tu veux quelque chose pendant que j'y suis ?"
    kael "Un verre d'eau, merci."
    elias "Avec un couvercle ?"
    kael "Non, Elias. Je sais tenir un verre."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes013:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — UNE NOUVELLE VOCATION{/size}"
    $ kd_music_cue(audio.music_comedy_01, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("elias", "neutre", 0.17), ("kael", "neutre", 0.52), ("noam", "neutre", 0.87)])
    elias "Noam, je lui ai raconté comment t'as réparé le boîtier. Il paraît que tu pourrais nous filer un coup de main sur d'autres trucs."
    kael "Ce n'est pas tout à fait ce que j'ai dit."
    noam "Attends, j'ai juste raccordé des câbles. Vous voulez pas me laisser manger tranquille avant de me confier la station ?"
    elias "Bah, c'est comme ça qu'on commence ! Moi, la première fois que j'ai ouvert un appareil, c'était une radio. J'avais huit ans, j'étais persuadé qu'il y avait une petite batterie à récupérer dedans."
    kael "Et ?"
    elias "J'ai jamais trouvé où elle était."
    kael "Elle était probablement dans le compartiment à piles."
    elias "Ouais, enfin, maintenant je le sais."
    noam "T'as réussi à la remonter ?"
    elias "Pas vraiment. Mais mon père l'a gardée pendant des années, parce que quand on tapait dessus elle captait une station."
    kael "Noam, si jamais Elias te propose de démonter quelque chose pour t'expliquer comment ça fonctionne, viens me chercher."
    elias "Oh, ça va. Je suis plus un enfant."
    noam "Je veux bien que tu m'expliques comment marche le distributeur de boissons, par contre."
    elias "Ah ! Alors ça, justement..."
    kael "Sans le démonter."
    elias "... Mais on peut regarder derrière ?"
    kael "Non."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes014:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LES BRUITS DU SYSTÈME{/size}"
    $ kd_music_cue(audio.music_mystery_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("kael", "neutre", 0.27), ("nyra", "neutre", 0.73)])
    nyra "Tu es certain que ce bruit venait de la transmission ?"
    kael "Non. C'est pour ça que je réécoute l'enregistrement. Si je pouvais isoler les fréquences de la ventilation, ce serait déjà beaucoup plus simple."
    nyra "Tu veux que je coupe la ventilation ?"
    kael "Surtout pas. Je vais me débrouiller."
    nyra "Je plaisantais, Kael."
    kael "Ah. Désolé, j'ai un peu de mal à suivre depuis ce matin."
    nyra "Ça fait combien de temps que tu écoutes la même séquence ?"
    kael "Une vingtaine de minutes. Il y a ce bruit, là, juste avant que la voix s'interrompe."
    nyra "C'est un frottement ?"
    kael "Je sais pas. Ça pourrait aussi être quelqu'un qui a bougé son siège. J'ai demandé aux autres, personne ne se souvient de ce qu'il faisait à ce moment-là."
    nyra "Moi, je me souviens qu'Elias a renversé quelque chose."
    kael "Encore ?"
    nyra "Son stylo, cette fois. Tu devrais peut-être lui demander."
    kael "Attends... Ah, merde. Ça correspond exactement."
    nyra "Bien. On peut passer au reste de l'enregistrement, maintenant ?"
    kael "Oui. J'aurais vraiment préféré que ce soit un indice intéressant."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes015:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — ENCORE UN TOUR{/size}"
    $ kd_music_cue(audio.music_comedy_01, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("elen", "neutre", 0.17), ("mara", "neutre", 0.52), ("lysa", "neutre", 0.87)])
    elen "Bon, on fait un dernier tour et après on range. Je vous préviens, j'ai promis qu'on laisserait la salle propre."
    mara "C'est toi qui as dit ça il y a trois tours."
    elen "Oui, mais vous êtes incapables de terminer une partie correctement ! Lysa, tu peux arrêter de retenir la bouteille avec ton doigt ?"
    lysa "Je l'empêche de tomber de la table. C'est un service que je vous rends."
    mara "Elle était en train de s'arrêter sur toi."
    lysa "Coïncidence."
    elen "Tu sais quoi ? On va remplacer la bouteille par autre chose."
    mara "Par quoi ?"
    elen "Je sais pas. Une cuillère, tiens."
    lysa "Une cuillère. Tu comptes la faire tourner sur son manche ?"
    elen "Attends, laisse-moi essayer !"
    mara "Elle bouge pas."
    elen "Je vois, merci."
    lysa "On pourrait tirer les noms au hasard sur des petits bouts de papier. Ce serait moins compliqué."
    mara "Ou alors on pourrait juste poser nos questions aux gens qu'on veut."
    elen "Mais c'est plus un jeu !"
    lysa "Ah, parce que jusqu'ici on jouait ?"
    elen "... Aide-moi à ranger, toi."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
