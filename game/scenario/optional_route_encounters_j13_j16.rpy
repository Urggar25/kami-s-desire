# Rencontres optionnelles sur les trajets J13 à J16.
# Courtes, contournables et sans modification de l'enquête.

label KD_ROUTE_J13_JULIAN:
    $ kd_secondary_music_begin()
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    "Julian me rattrape avant le croisement qui mène à la cafétéria."
    menu:
        "Échanger quelques mots avec Julian.":
            $ kd_music_cue(audio.music_comedy_01, fadein=1.0, fadeout=0.7)
            $ showGroup([("julian", "sourire", 0.35), ("noam", "fatigue", 0.65)])
            $ kd_direct.begin("casual", auto=False)
            $ kd_direct.two_shot("julian", "noam", duration=.32)
            julian "Tu vas déjeuner avec les autres ?"
            noam "C'était l'idée."
            julian "Parfait. Ça fait au moins une personne qui ne m'a pas annoncé une catastrophe aujourd'hui."
            noam fatigue "Laisse-moi finir mon café avant de te répondre."
            $ kd_direct.shot("reaction", "julian", hold=0)
            julian hesitation "Ah. À ce point-là ?"
            noam "J'ai mal dormi, c'est tout."
            julian sourire "Alors je vais éviter mon grand discours sur les vertus du petit-déjeuner."
            noam taquin "Tu en avais vraiment préparé un ?"
            julian "Je suis toujours prêt à prendre la parole."
            $ kd_direct.end()
            $ hideGroup()
        "Continuer vers la cafétéria.":
            pass
    $ kd_secondary_music_end()
    return
label KD_ROUTE_J13_ELIAS:
    $ kd_secondary_music_begin()
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    "Elias passe dans le couloir, une boîte de petites pièces sous le bras."
    menu:
        "Parler à Elias.":
            $ kd_music_cue(audio.music_friendship_02, fadein=1.0, fadeout=0.7)
            $ showGroup([("elias", "neutre", 0.35), ("noam", "fatigue", 0.65)])
            $ kd_direct.begin("casual", auto=False)
            $ kd_direct.two_shot("elias", "noam", duration=.32)
            elias "Hé, Noam. T'as besoin d'un coup de main ?"
            noam "Pourquoi tu me demandes ça ?"
            elias "Tu regardes ta tablette comme si elle allait t'exploser à la figure."
            noam reflexion "C'est pas un problème technique."
            elias taquin "Pour une fois ? Je vais noter la date."
            noam "Tu fais que réparer les affaires des autres, ici ?"
            $ kd_direct.shot("close", "elias", hold=0)
            elias fatigue "Disons que ça m'évite de trop réfléchir au reste."
            noam "Pas bête, comme méthode."
            elias sourire "Si tu changes d'avis, tu sais où trouver l'atelier."
            $ kd_direct.end()
            $ hideGroup()
        "Retourner directement dans sa chambre.":
            pass
    $ kd_secondary_music_end()
    return

default j14_tomas_route_seen = False
default j14_lysa_route_seen = False

label KD_ROUTE_J14_TOMAS:
    $ kd_secondary_music_begin()
    $ succes_ch5_encounter("j14_tomas")
    $ j14_tomas_route_seen = True
    scene couloir_cafeteria at adaptive_fullscreen with dissolve
    $ kd_music_cue(audio.music_comedy_02, fadein=1.0, fadeout=0.7)
    $ showGroup([("tomas", "raison", 0.35), ("noam", "fatigue", 0.65)])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("tomas", "noam", duration=.32)
    tomas raison "Noam ! Tu as lu la proposition de demain ?"
    noam fatigue "Nyra vient de m'en parler. Je vais manger, là."
    $ kd_direct.shot("medium", "tomas", hold=0)
    tomas raison "Tu n'imagines même pas tout ce que les gens ignorent. J'ai vu énormément de choses à ARCHIVE, des choses dont je n'ai pas le droit de parler à cause des Commandements et des règles de censure. Même quand quelqu'un me pose une question dont je connais la réponse, je dois faire attention à ce que je lui dis."
    tomas raison "Et ça ne concerne pas uniquement les grands dossiers. Je me souviens d'une demande toute simple, sur un document qui avait été publié des années auparavant. La personne voulait seulement savoir pourquoi elle ne pouvait plus le consulter. Je connaissais la réponse, mais pour lui expliquer le motif du retrait, il fallait déjà que je révèle une information qui n'était plus publique."
    tomas reflechit "Le problème, c'est que les différents niveaux d'accès n'ont pas tous été définis en même temps. Certaines restrictions viennent des Commandements, d'autres des procédures internes. Il y a aussi les documents dont le contenu est accessible mais pas les annexes. Et pour les annexes, ça dépend encore du type de document."
    tomas raison "D'ailleurs, il faudrait que je vous explique comment on classe les demandes. On a un système assez particulier, mais il faut commencer par les catégories qui existaient avant Kami, sinon on ne comprend pas pourquoi on en a conservé certaines. Alors, il y a d'abord les documents qui..."
    $ kd_direct.shot("reaction", "noam", hold=0)
    "Mon ventre gargouille. Je fais un pas vers la cafétéria, puis un deuxième. Tomas regarde toujours droit devant lui."
    $ kd_direct.leave("noam", fast=True)
    tomas raison "Et dans cette catégorie, il y a deux sous-catégories. Enfin, il y en avait trois à l'origine, mais ça, c'est un autre problème..."
    "Je m'éloigne discrètement. Il continue à parler."
    $ kd_direct.end()
    $ hideGroup()
    $ kd_secondary_music_end()
    return
label KD_ROUTE_J14_LYSA:
    $ kd_secondary_music_begin()
    $ succes_ch5_encounter("j14_lysa")
    $ unlock_succes("succes031")
    $ j14_lysa_route_seen = True
    scene couloir_cafeteria at adaptive_fullscreen with dissolve
    $ kd_music_cue(audio.music_friendship_02, fadein=1.0, fadeout=0.7)
    $ showGroup([("lysa", "blase", 0.35), ("noam", "inquiet", 0.65)])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("lysa", "noam", duration=.32)
    lysa "Tu retournes déjà te coucher ?"
    noam "Non, je vais voir Sael. Elle m'a demandé de passer dans sa chambre."
    lysa neutre "Ah. Elle m'a rien dit, à moi. Ça va, sinon ? T'as pu manger tranquillement ?"
    noam fatigue "À peu près. Mara avait pas l'air ravie de me voir."
    lysa "Ouais, elle est encore énervée. Laisse-lui un peu de temps."
    $ kd_direct.two_shot("lysa", "noam", duration=.32)
    noam reflexion "Tu crois que ça va aller avec Sael ?"
    lysa blase "J'en sais rien, Noam. J'étais pas là quand elle t'a parlé. Si ça part en engueulade, t'es pas obligé de rester."
    noam "Ouais. À plus tard."
    $ kd_direct.end()
    $ hideGroup()
    $ kd_secondary_music_end()
    return

default j15_elen_route_seen = False

label KD_ROUTE_J15_ELEN:
    $ kd_secondary_music_begin()
    $ succes_ch5_encounter("j15_elen")
    $ j15_elen_route_seen = True
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    $ kd_music_cue(audio.music_friendship_01, fadein=1.0, fadeout=0.7)
    $ showGroup([("elen", "inquiet", 0.35), ("noam", "fatigue", 0.65)])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("elen", "noam", duration=.32)
    elen inquiet "Noam ! T'as mangé aujourd'hui ?"
    noam reflexion "Ouais. J'ai trouvé de quoi manger dans ma chambre."
    elen sourire "Ah, tant mieux ! Goumi a fait des trucs avec de la pomme, tu sais. Ils étaient un peu mous, mais je les ai trouvés super bons."
    noam fatigue "Je passerai peut-être en prendre plus tard."
    $ kd_direct.shot("close", "elen", hold=0)
    elen hesitation "Tu sais, pour l'autre jour... J'ai pas aimé quand tu m'as crié dessus."
    $ kd_direct.shot("close", "noam", hold=0)
    noam hesitation "Ouais. J'aurais pas dû te repousser. Désolé."
    elen inquiet "Je voulais juste que tu t'assoies. J'ai cru que t'allais tomber."
    noam fatigue "Je sais."
    $ kd_direct.two_shot("elen", "noam", duration=.32)
    elen sourire "Bon, je vais rejoindre les autres. Viens manger avec nous ce soir, si t'as envie."
    noam sourire "Je vais essayer."
    $ kd_direct.end()
    $ hideGroup()
    $ kd_secondary_music_end()
    return
label KD_ROUTE_J16_JULIAN:
    $ kd_secondary_music_begin()
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    "Julian s'arrête à ma hauteur et m'observe avec une curiosité peu discrète."
    menu:
        "Écouter Julian.":
            $ kd_music_cue(audio.music_comedy_01, fadein=1.0, fadeout=0.7)
            $ showGroup([("julian", "sourire", 0.35), ("noam", "fatigue", 0.65)])
            julian "Tu fais cette tête depuis combien de temps ?"
            noam "Quelle tête ?"
            julian "Celle du type qui se prépare à interroger tout le Conclave."
            noam reflexion "J'ai juste mal dormi."
            julian "C'est fou, ici tout le monde dort mal et personne n'a jamais envie d'en parler."
            noam taquin "Tu tiens à entendre le récit de mes insomnies ?"
            julian hesitation "À la réflexion, non."
            noam "Alors on va manger."
            julian sourire "Voilà une proposition que je soutiens sans amendement."
            $ hideGroup()
        "Rejoindre la cafétéria.":
            pass
    $ kd_secondary_music_end()
    return
label KD_ROUTE_J16_TOMAS:
    $ kd_secondary_music_begin()
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    "Tomas sort des Archives, sa tablette serrée contre lui."
    menu:
        "Répondre à Tomas.":
            $ kd_music_cue(audio.music_suspicion, fadein=1.0, fadeout=0.7)
            $ showGroup([("tomas", "reflexion", 0.35), ("noam", "inquiet", 0.65)])
            tomas "Tu viens consulter les dossiers sur M16 ?"
            noam hesitation "Pourquoi cette question ?"
            tomas "Je t'ai vu regarder vers les Archives. Je pensais que tu cherchais les mêmes documents que nous."
            noam "J'ai autre chose à vérifier."
            tomas "Ah. Tu veux que je t'aide à retrouver un fichier ?"
            noam desaccord "Non, merci. Je préfère regarder tout seul."
            tomas inquiet "D'accord. Je voulais pas être indiscret."
            noam fatigue "Je sais. Désolé."
            tomas "Si tu ne trouves pas, le terminal classe les dossiers par date."
            $ hideGroup()
        "Entrer directement aux Archives.":
            pass
    $ kd_secondary_music_end()
    return
