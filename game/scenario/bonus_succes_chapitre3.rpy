# Scènes bonus indépendantes : aucune variable de route modifiée.

label bonus_succes016:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — UNE FOUILLE EXEMPLAIRE{/size}"
    $ kd_music_cue(audio.music_comedy_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("noam", "neutre", 0.27), ("lysa", "neutre", 0.73)])
    lysa "Tu as regardé dans la salle de bain ?"
    noam "Oui. J'ai même regardé derrière les serviettes, au cas où j'aurais posé quelque chose dessus sans m'en rendre compte."
    lysa "Et la poubelle ?"
    noam "... Non."
    lysa "C'est pas une accusation, hein. Des fois on jette des trucs avec les emballages."
    noam "Je sais, mais j'ai vraiment pas envie de fouiller ma poubelle devant toi."
    lysa "Très bien. Je peux me retourner."
    noam "C'est pas la question ! Elle est presque vide, je l'aurais vu."
    lysa "Alors pourquoi tu regardes sous ton oreiller pour la troisième fois ?"
    noam "Parce que c'est là que je pose mes affaires quand je me change. Je sais très bien que ça peut glisser derrière le lit."
    lysa "Tiens, regarde plutôt entre le matelas et le mur."
    noam "... Oh ! Ma chaussette !"
    lysa "Toutes mes félicitations."
    noam "Je la cherchais depuis avant-hier !"
    lysa "Tu peux arrêter de sourire et la sortir, s'il te plaît ? On a toujours pas retrouvé ce qu'on était venus chercher."
    noam "Oui. Désolé. Mais j'étais vraiment content de la retrouver."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes017:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — UNE PAUSE{/size}"
    $ kd_music_cue(audio.music_friendship_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("kael", "neutre", 0.27), ("nyra", "neutre", 0.73)])
    nyra "Assieds-toi un peu, Kael. Je t'ai apporté de quoi manger."
    kael "Merci. Tu peux poser ça là, je finirai après."
    nyra "Non, ça fait déjà deux fois que tu me dis ça. Je vais rester ici, de toute façon."
    kael "Je suis en train de vérifier quelque chose. Si j'arrête maintenant, je vais devoir reprendre une partie des relevés."
    nyra "Note l'endroit où tu en es. Tu reprendras après."
    kael "... Tu faisais pareil quand tu travaillais sur Orbite ?"
    nyra "Oui. Sauf que personne ne venait m'apporter à manger."
    kael "Ah. Je pensais que tu prenais toujours tes pauses à l'heure."
    nyra "Quand je suis arrivée sur le Conclave, j'avais prévu de le faire. Ça n'a pas tenu deux jours."
    kael "Moi non plus. Le pire c'est que j'ai l'impression de travailler tout le temps et de passer à côté de la moitié des choses."
    nyra "Je ne vais pas te dire que tout va bien. Mais si tu continues comme ça, je vais finir par devoir surveiller aussi tes erreurs."
    kael "C'est une façon assez désagréable de me demander de manger."
    nyra "Tu préfères que je te fasse un joli petit sandwich en forme de cœur ?"
    kael "... Non, ça ira. Passe-moi le pain."
    nyra "Voilà. Je vais en prendre aussi."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes018:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — UNE CHAMBRE POUR DEUX{/size}"
    $ kd_music_cue(audio.music_friendship_01, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("iris", "neutre", 0.27), ("kael", "neutre", 0.73)])
    iris "Il me faut des couvertures propres. Deux, si tu peux en trouver. Et de l'eau."
    kael "Je peux en récupérer dans les réserves, mais il faudrait que tu me dises à quelle heure tu veux que je passe."
    iris "Quand il n'y a personne dans le couloir, évidemment. Je vais pas te faire un planning sur la porte."
    kael "Je te demande juste de ne pas me laisser poireauter devant ta chambre avec une pile de couvertures."
    iris "Je sais, désolée. J'ai presque pas dormi et je commence à avoir mal au dos."
    kael "Tu peux prendre mon oreiller si tu veux. J'en ai un deuxième."
    iris "Tu as deux oreillers ?"
    kael "Oui. J'en mets un sous mes jambes quand je dors."
    iris "Ah. C'est pas une mauvaise idée."
    kael "Tu comptes dormir où, cette nuit ?"
    iris "Sur le sol, probablement. Elle ne prend pas beaucoup de place mais j'aimerais éviter de la réveiller."
    kael "Je vais te chercher de quoi t'installer aussi. Tu nous serviras à rien si tu te fais mal."
    iris "Merci. Et si Elias demande pourquoi tu transportes toutes ces affaires, ne lui dis surtout pas que c'est pour moi."
    kael "Qu'est-ce que je lui dis, alors ?"
    iris "... Que tu as froid."
    kael "Avec deux couvertures et un oreiller ?"
    iris "Oui ! Débrouille-toi !"
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes019:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — UN ARTICLE DE TROP{/size}"
    $ kd_music_cue(audio.music_kami, fadein=1.2, fadeout=0.6)
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Pour information, je n'ai jamais prétendu que le règlement était parfait. Il est parfaitement utilisable, ce qui est une nuance que mes chers représentants semblent avoir du mal à saisir."
    kami "Prenons notre petite invitée, par exemple. On me demande de citer une règle, je cite une règle, et voilà qu'on se met à discuter de la définition des mots."
    kami "J'aurais dû ajouter un paragraphe sur les gens qui font semblant de ne pas comprendre les phrases simples."
    kami "Non, attends. Ce serait un paragraphe sur les gens qui font semblant de ne pas comprendre les paragraphes. On risque d'y passer la journée."
    kami "Goumi ? Tu peux me rappeler de ne jamais organiser de concours de lecture juridique avec Noam ?"
    kami "... Ah, oui. Tu n'es pas dans cette pièce."
    kami "Bon. Il me reste un peu de temps avant ma prochaine annonce. Voyons ce qu'ils font."
    kami "Oh, quelqu'un a laissé une cuillère dans un verre. Voilà un problème que je suis absolument certaine de pouvoir résoudre sans consultation parlementaire."
    kami "Enfin... Non. Ils seraient capables de demander un vote."
    kami "Je vais laisser la cuillère tranquille."
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes020:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — ON A ENTENDU{/size}"
    $ kd_music_cue(kd_ost("music_hope", "music_friendship_01"), fadein=1.2, fadeout=0.6)
    scene black
    play sound "audio/sfx_beep.mp3" volume 0.22
    "Le téléphone vibre sur une table encombrée. Une femme le prend, lit le message et le tend aussitôt à son voisin."
    "« Attends, fais voir. C'est bien une diffusion du Conclave ? »"
    "« Je crois. Il y a un numéro, mais ça coupe dès que j'essaie de rappeler. »"
    "Dehors, plusieurs personnes discutent encore devant l'entrée. L'homme ouvre la fenêtre."
    "« Hé ! Vous pouvez venir deux minutes ? Il y a quelque chose qui vient de passer sur mon téléphone. »"
    "« Si c'est encore une annonce de Kami, j'ai déjà entendu. »"
    "« Non, justement. Écoute. »"
    play sound "audio/sfx_static.mp3" volume 0.22
    "Le message se répète, couvert par des grésillements. Une autre personne sort son propre téléphone."
    "« J'ai reçu la même chose ! On devrait prévenir ceux qui sont partis chercher du matériel. »"
    "« Tu as le numéro de ta sœur ? »"
    "« Oui, je l'appelle. »"
    play sound "audio/sfx_creak.mp3" volume 0.3
    "Le voisin ramasse sa veste. Une chaise se renverse derrière lui, mais personne ne s'arrête pour la remettre en place."
    "« Allez, on bouge. On discutera de tout ça après. »"
    scene black with dissolve
    $ kd_secondary_music_end()
    return
label bonus_succes021:
    $ kd_secondary_music_begin()
    stop music fadeout 0.4
    scene black with dissolve
    centered "{size=38}BONUS — LE GRAND DÉBAT{/size}"
    $ kd_music_cue(audio.music_comedy_02, fadein=1.2, fadeout=0.6)
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("julian", "neutre", 0.27), ("noam", "neutre", 0.73)])
    julian "Tu as pris ma tasse."
    noam "Pardon ?"
    julian "Celle que tu tiens. Je l'avais posée ici en arrivant."
    noam "Mais elles sont toutes pareilles, Julian. Je viens de la prendre dans le distributeur."
    julian "La mienne aussi venait du distributeur. Elle était posée à cet endroit précis."
    noam "D'accord, mais elle était vide ?"
    julian "Oui."
    noam "Et tu n'avais pas encore bu dedans ?"
    julian "Non. Quel rapport ?"
    noam "Bah, prends-en une autre ! Je vais pas me disputer avec toi pour une tasse propre !"
    julian "Je te signale simplement que tu aurais pu me demander avant de prendre un objet que j'avais réservé."
    noam "Comment j'étais censé savoir qu'elle était réservée ? Il fallait mettre un petit panneau avec ton nom !"
    julian "J'avais posé ma cuillère à côté."
    noam "... La cuillère qui est dans ta main ?"
    julian "Oui, celle-là."
    noam "Tu l'as reprise ! C'est pour ça que j'ai cru que la tasse était libre !"
    julian "Très bien. Garde-la."
    noam "Merci."
    julian "Mais la prochaine fois, pose la question."
    noam "Je vais boire dans ma gourde."
    $ hideGroup()
    scene black with dissolve
    $ kd_secondary_music_end()
    return
