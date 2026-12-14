# Rencontres facultatives sur les navigations J17 à J24.
# Dialogues courts, sans indice indispensable et sans effet sur l'intrigue.

label KD_ROUTE_J17_LYSA:
    $ kd_secondary_music_begin()
    $ j17_lysa_seen = True
    scene couloir_dortoir at adaptive_fullscreen
    $ kd_music_cue(audio.music_suspicion, fadein=1.0, fadeout=0.7)
    $ showGroup([("lysa", "blase", 0.35), ("noam", "inquiet", 0.65)])
    $ kd_direct.begin("intimate", auto=False)
    $ kd_direct.two_shot("lysa", "noam", duration=.32)
    noam "Lysa ! T'as deux minutes ?"
    lysa neutre "Si c'est pour que je te prête encore mon café, non."
    noam inquiet "Non, j'ai besoin d'un service. Tu pourrais dire aux autres de venir à la cafétéria ? J'ai un truc important à leur expliquer."
    lysa reflexion "À tout le monde ? Tu sais que la moitié d'entre eux fait encore la gueule quand on prononce ton nom ?"
    noam fatigue "Je sais. C'est justement pour ça que je préfère que ce soit toi qui leur demandes."
    lysa "Bon. Je leur envoie un message, mais il va falloir que tu leur parles toi-même. Je vais pas leur promettre que tu as une bonne nouvelle."
    noam "Non, surtout pas."
    $ kd_direct.shot("close", "lysa", hold=0)
    lysa inquiet "C'est si grave que ça ?"
    noam hesitation "Je préfère vous le dire à tous en même temps."
    lysa neutre "D'accord. Va à la cafétéria, je vais essayer de les faire venir."
    noam "Merci."
    $ kd_direct.end()
    $ hideGroup()
    $ kd_secondary_music_end()
    return

default j18_julian_seen = False

label KD_ROUTE_J18_JULIAN:
    $ kd_secondary_music_begin()
    $ j18_julian_seen = True
    scene couloir_cafeteria at adaptive_fullscreen
    $ kd_music_cue(audio.music_politics, fadein=1.0, fadeout=0.7)
    $ showGroup([("julian", "neutre", 0.35), ("noam", "fatigue", 0.65)])
    $ kd_direct.begin("debate", auto=False)
    $ kd_direct.two_shot("julian", "noam", duration=.32)

    noam "Julian, t'as entendu Nyra tout à l'heure ?"
    julian "Oui. Et elle n'est pas la seule à commencer à douter. Tomas compte déjà le nombre de votes qu'on risque de perdre."
    noam "Tu crois qu'on devrait continuer malgré tout ?"
    julian "Évidemment. Il fallait s'attendre à ce que Kami nous mette la pression. Je suis simplement étonné que Nyra soit la première à céder."
    noam reflexion "Elle a pas complètement tort. Si elle annule vraiment le Conclave, on risque de passer à côté de choses importantes."
    $ kd_direct.shot("close", "julian", hold=0)
    julian "Et si on reprend maintenant, on lui apprend exactement comment nous faire obéir la prochaine fois. Tu peux être certain que je ne vais pas lui donner cette satisfaction."
    noam "T'as l'air plutôt sûr de toi."
    julian sourire "Quelqu'un doit bien l'être. Si les autres commencent à hésiter, je vais leur rappeler pourquoi on a pris cette décision. J'espère que tu feras de même."
    $ kd_direct.two_shot("julian", "noam", duration=.32)
    noam "Je dois surtout trouver Elias, là."
    julian "Très bien. Mais réfléchis à ce que je viens de te dire."
    $ kd_direct.end()
    $ hideGroup()
    $ kd_secondary_music_end()
    return
label KD_ROUTE_J19_ELEN:
    $ kd_secondary_music_begin()
    $ j19_elen_seen = True
    scene couloir_cafeteria at adaptive_fullscreen
    $ kd_music_cue(audio.music_friendship_02, fadein=1.0, fadeout=0.7)
    $ showGroup([("elen", "inquiet", 0.35), ("noam", "fatigue", 0.65)])

    elen "Noam, t'as une minute ? J'ai l'impression que Mara t'en veut vraiment."
    noam "Elle est persuadée qu'elle était pas avec moi hier. Je sais même plus comment lui expliquer."
    elen inquiet "Je sais pas ce qui s'est passé, mais ça sert à rien de vous disputer devant tout le monde. On pourrait peut-être lui reparler quand elle sera plus calme."
    noam "Je vais rentrer dans ma chambre pour l'instant."
    elen "D'accord. Si tu as besoin de parler à quelqu'un, tu peux m'envoyer un message. Même si c'est juste pour te changer les idées."
    noam "Merci, Elen."

    $ hideGroup()
    $ kd_secondary_music_end()
    return
