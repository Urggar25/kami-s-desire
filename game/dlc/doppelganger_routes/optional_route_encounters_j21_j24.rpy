# Exclusif au DLC « Les autres vies ».
label KD_ROUTE_J22_NYRA:
    $ kd_secondary_music_begin()
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    "Nyra vérifie une liste sur sa tablette devant les dortoirs. Plusieurs sacs attendent près des portes."
    menu:
        "Discuter des préparatifs avec Nyra.":
            $ succes_j22_nyra = True
            $ kd_music_cue(audio.music_friendship_01, fadein=1.2, fadeout=0.8)
            $ showGroup([("nyra", "neutre", 0.35), ("noam", "neutre", 0.65)])
            nyra "Tu as défait ton sac, finalement ? Je vois que la moitié des gens ont laissé leurs affaires emballées."
            noam "Pas vraiment. J'avais tout préparé pour partir, alors j'ai laissé l'essentiel dedans."
            nyra "Je comprends. On a de nouveau du matériel à ranger, alors j'essaie de ne pas mélanger ce qu'on emporte avec ce qui appartient au Conclave."
            noam taquin "Tu fais aussi l'inventaire de nos valises ?"
            nyra "Non, rassure-toi. Je n'ai aucune envie de compter tes chaussettes."
            noam sourire "Me voilà rassuré."
            nyra reflexion "Pense juste à vérifier que tu as encore ton badge avant de partir. Avec tous ces sacs, on va bien finir par en perdre un."
            noam "Bonne idée. Merci."
            $ hideGroup()
        "Rejoindre la cafétéria.":
            pass
    $ kd_secondary_music_end()
    return
label KD_ROUTE_J24_JULIAN:
    $ kd_secondary_music_begin()
    scene couloir_cafeteria at adaptive_fullscreen with dissolve
    "Julian s'arrête à côté de moi, une tasse vide dans la main."
    menu:
        "Échanger quelques mots avec Julian.":
            $ kd_music_cue(audio.music_comedy_01, fadein=1.2, fadeout=0.8)
            $ showGroup([("julian", "sourire", 0.35), ("noam", "neutre", 0.65)])
            julian "Alors, on prépare déjà le grand discours de victoire ?"
            noam "On n'a même pas encore terminé le texte."
            julian "Détail technique. Un bon orateur doit toujours prévoir les applaudissements."
            noam taquin "Tu pourrais commencer par prévoir les objections."
            julian hesitation "C'est pour ça que je laisse Tomas et toi travailler."
            noam "Très généreux."
            julian sourire "Je viendrai applaudir si vous arrivez à mettre tout le monde d'accord."
            noam reflexion "On n'y est pas encore."
            julian "Justement. Je préfère garder un peu d'optimisme pour nous deux."
            $ hideGroup()
        "Continuer vers les Archives.":
            pass
    $ kd_secondary_music_end()
    return
