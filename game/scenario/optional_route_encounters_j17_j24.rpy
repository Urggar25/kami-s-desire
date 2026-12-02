# Rencontres facultatives sur les navigations J17 à J24.
# Dialogues courts, sans indice indispensable et sans effet sur l'intrigue.

label KD_ROUTE_J17_LYSA:
    $ j17_lysa_seen = True
    scene couloir_dortoir at adaptive_fullscreen
    $ showGroup([("lysa", "blase", 0.35), ("noam", "inquiet", 0.65)])
    noam "Lysa ! T'as deux minutes ?"
    lysa neutre "Si c'est pour que je te prête encore mon café, non."
    noam inquiet "Non, j'ai besoin d'un service. Tu pourrais dire aux autres de venir à la cafétéria ? J'ai un truc important à leur expliquer."
    lysa reflexion "À tout le monde ? Tu sais que la moitié d'entre eux fait encore la gueule quand on prononce ton nom ?"
    noam fatigue "Je sais. C'est justement pour ça que je préfère que ce soit toi qui leur demandes."
    lysa "Bon. Je leur envoie un message, mais il va falloir que tu leur parles toi-même. Je vais pas leur promettre que tu as une bonne nouvelle."
    noam "Non, surtout pas."
    lysa inquiet "C'est si grave que ça ?"
    noam hesitation "Je préfère vous le dire à tous en même temps."
    lysa neutre "D'accord. Va à la cafétéria, je vais essayer de les faire venir."
    noam "Merci."
    $ hideGroup()
    return

default j18_julian_seen = False

label KD_ROUTE_J18_JULIAN:
    $ j18_julian_seen = True
    scene couloir_cafeteria at adaptive_fullscreen
    $ showGroup([("julian", "neutre", 0.35), ("noam", "fatigue", 0.65)])

    noam "Julian, t'as entendu Nyra tout à l'heure ?"
    julian "Oui. Et elle n'est pas la seule à commencer à douter. Tomas compte déjà le nombre de votes qu'on risque de perdre."
    noam "Tu crois qu'on devrait continuer malgré tout ?"
    julian "Évidemment. Il fallait s'attendre à ce que Kami nous mette la pression. Je suis simplement étonné que Nyra soit la première à céder."
    noam reflexion "Elle a pas complètement tort. Si elle annule vraiment le Conclave, on risque de passer à côté de choses importantes."
    julian "Et si on reprend maintenant, on lui apprend exactement comment nous faire obéir la prochaine fois. Tu peux être certain que je ne vais pas lui donner cette satisfaction."
    noam "T'as l'air plutôt sûr de toi."
    julian sourire "Quelqu'un doit bien l'être. Si les autres commencent à hésiter, je vais leur rappeler pourquoi on a pris cette décision. J'espère que tu feras de même."
    noam "Je dois surtout trouver Elias, là."
    julian "Très bien. Mais réfléchis à ce que je viens de te dire."

    $ hideGroup()
    return

label KD_ROUTE_J19_ELEN:
    scene couloir_cafeteria at adaptive_fullscreen with dissolve
    "Elen me rejoint près de la sortie, tandis que les voix des autres résonnent encore derrière elle."
    menu:
        "Rester quelques instants avec Elen.":
            $ showGroup([("elen", "inquiet", 0.35), ("noam", "fatigue", 0.65)])
            elen "Tu rentres déjà ? Il reste encore du monde."
            noam "J'ai besoin de me poser un peu."
            elen "Tu pourrais rester avec nous. Ça te changerait peut-être les idées."
            noam reflexion "Je crois pas que ça suffirait."
            elen inquiet "Tu sais, t'es pas obligé de régler tous tes problèmes tout seul."
            noam "Je sais. Mais ce soir, j'aimerais juste être tranquille."
            elen sourire "D'accord. Si tu changes d'avis, on sera encore là un moment."
            noam sourire "Merci, Elen."
            elen "Essaie au moins de dormir un peu."
            $ hideGroup()
        "Retourner directement au dortoir.":
            pass
    return

