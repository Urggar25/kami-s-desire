# Rencontres facultatives dans les explorations dirigées, J9 à J12.
# Aucun changement d'indice, de vote ou de relation. Un seul passage par trajet.

label KD_ROUTE_J9_ELEN:
    $ kd_secondary_music_begin()
    $ j901_elen_route_seen = True
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    # Rencontre courte : conserver la musique du trajet.
    $ kd_music_cue(audio.music_friendship_01, fadein=1.0, fadeout=0.7)
    $ showGroup([("elen", "inquiet", 0.32), ("noam", "neutre", 0.68)])
    "Elen arrive en trottinant derrière moi. Elle me prend par le poignet."
    elen "Noam ! Viens, vite ! J'ai FAIM !"
    noam surpris "Attends, je vais aussi au Conclave !"
    elen "J'ai demandé à Goumi un bout de pain, même ça il a refusé. Il m'a répété l'annonce de Kami trois fois !"
    noam "Tu comptais manger pendant la réunion ?"
    elen "Bah oui ! Si elle voulait pas perdre de temps, elle avait qu'à nous laisser manger !"
    window hide
    with hpunch
    pause 0.25
    "Elle me tire en avant. Je dois accélérer pour ne pas trébucher."
    elen triste "J'aimais bien ces deux journées, moi. On pouvait se lever tranquillement, faire des trucs ensemble..."
    noam "Moi aussi. On aurait pu en avoir une troisième."
    elen "Bon, on entre et on règle ça vite. Après, je prends deux petits-déjeuners."
    $ hideGroup()
    $ kd_secondary_music_end()
    return
label KD_ROUTE_J9_TOMAS:
    $ kd_secondary_music_begin()
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    "Tomas consulte sa tablette près d'un croisement. Il relève les yeux quand j'approche."
    menu:
        "Écouter Tomas.":
            $ kd_music_cue(audio.music_politics, fadein=1.0, fadeout=0.7)
            $ showGroup([("tomas", "reflexion", 0.35), ("noam", "neutre", 0.65)])
            tomas reflexion "Noam, tu peux me dire si cette formulation est claire ?"
            noam "Tu travailles encore sur le texte ?"
            tomas "Je vérifie qu'on parle bien de la même chose quand on dit « rétablir les échanges »."
            noam "Tu devrais peut-être poser la question pendant le débat."
            tomas inquiet "Justement. J'aimerais éviter qu'on découvre après le vote que chacun avait compris autre chose."
            noam reflexion "Alors dis-le comme ça. Tout le monde comprendra."
            tomas sourire "C'est probablement plus simple que les trois phrases que j'avais préparées."
            noam taquin "Tu vois, je suis utile."
            $ hideGroup()
        "Continuer vers la salle du Conclave.":
            pass
    $ kd_secondary_music_end()
    return
label KD_ROUTE_J10_LYSA:
    $ kd_secondary_music_begin()
    $ j10011_lysa_route_seen = True
    scene couloir_dortoir at adaptive_fullscreen, j10_heat with dissolve
    $ kd_music_cue(audio.music_friendship_02, fadein=1.0, fadeout=0.7)
    $ showGroup([("lysa", "blase", 0.35), ("noam", "fatigue", 0.65)])
    "Lysa est arrêtée près d'une bouche d'aération. Elle a relevé ses cheveux d'une main et tend l'autre sous la grille."
    noam neutre "Salut. Tu sens quelque chose ?"
    lysa blase "Non. Je pensais qu'il y aurait au moins un peu d'air dans le couloir, mais c'est pareil partout."
    noam fatigue "Dans ma chambre c'est horrible. J'ai dormi sans couverture et j'ai quand même réussi à tremper mon oreiller."
    lysa fatigue "Ah, toi aussi ? Ça me rassure. Je commençais à me demander si c'était moi qui faisais de la fièvre."
    "Elle lâche ses cheveux et s'essuie le front du revers de la main."
    lysa blase "J'ai même fini par retourner sous la douche trois fois cette nuit. À l'eau tiède, parce que j'arrivais pas à supporter l'eau froide en sortant du lit. Ça faisait du bien sur le moment, mais dix minutes après j'étais de nouveau en sueur. C'est étouffant."
    noam fatigue "T'as dû passer plus de temps dans ta salle de bain que dans ton lit."
    lysa neutre "À peu près, oui. Vers cinq heures j'ai arrêté d'essayer de dormir. J'ai ouvert ma porte pour faire un courant d'air, sauf que l'air du couloir était aussi chaud que celui de la chambre."
    noam reflexion "Tu crois qu'on peut régler la clim quelque part ? J'ai cherché sur l'écran de ma chambre, j'ai rien trouvé."
    lysa blase "J'ai regardé aussi. J'aurais au moins aimé pouvoir baisser la température de deux ou trois degrés. Même ma bouteille d'eau était tiède quand je me suis levée."
    noam fatigue "Ça va être sympa, le petit-déjeuner."
    lysa neutre "Si tu trouves des bouteilles fraîches, préviens-moi. J'ai pas très faim pour l'instant, j'ai surtout soif."
    "Elle essaie d'attacher ses cheveux, puis abandonne faute d'élastique."
    lysa fatigue "Je vais retourner en chercher un dans ma chambre. J'en ai forcément un quelque part."
    noam neutre "Je passe à la cafétéria. Je te garde une bouteille si j'en trouve."
    lysa sourire "Merci. Et bois aussi, hein. T'as vraiment pas une bonne tête."
    $ hideGroup()
    $ kd_secondary_music_end()
    return
label KD_ROUTE_J10_JULIAN:
    $ kd_secondary_music_begin()
    $ j10011_julian_route_seen = True
    scene couloir_cafeteria at adaptive_fullscreen, j10_heat_cafeteria with dissolve
    $ kd_music_cue(audio.music_politics, fadein=1.0, fadeout=0.7)
    $ showGroup([("julian", "sourire", 0.35), ("noam", "fatigue", 0.65)])
    julian sourire "Noam ! Tu as vu le communiqué de ce matin ? La majorité des campements a été dispersée. Je pense qu'on peut dire que mon intervention d'hier a été utile."
    noam neutre "On n'a pas de chiffres."
    julian "Certes, mais si je n'avais pas pris la parole, combien de personnes seraient restées sur place ? Il fallait bien que quelqu'un leur dise de partir. Je ne regrette absolument pas ce que j'ai fait."
    noam fatigue "Je ne dis pas le contraire. Mais on ne sait pas combien ont réussi à partir."
    julian hesitation "Non, je sais. J'ai demandé à Nyra de me prévenir dès qu'elle aurait les chiffres. Enfin... j'espère qu'elle en aura."
    "Julian regarde sa tablette, puis relève la tête."
    julian sourire "En attendant, si quelqu'un veut me remercier, je ne m'y opposerai pas."
    noam "J'y penserai. Je vais voir Elias, il essaie de réparer la ventilation."
    julian "Ah, excellent. Dis-lui qu'il a tout mon soutien."
    $ hideGroup()
    $ kd_secondary_music_end()
    return
label KD_ROUTE_J11_NYRA:
    $ kd_secondary_music_begin()
    $ j11011_nyra_route_seen = True
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    $ kd_music_cue(audio.music_friendship_02, fadein=1.0, fadeout=0.7)
    $ showGroup([("nyra", "raison", 0.35), ("noam", "fatigue", 0.65)])
    nyra raison "Noam, attends. Comment tu te sens depuis ce matin ?"
    noam fatigue "Mieux. J'ai plus de vertiges."
    nyra reflechit "Tu vas où ?"
    noam neutre "À l'Observation. Je voudrais vérifier un enregistrement."
    nyra raison "Non. Tu retournes dans ta chambre et tu t'allonges. Si tu as besoin d'un enregistrement, donne-moi le secteur, je m'en occupe."
    noam desaccord "Nyra, je suis resté allongé pendant des heures. Je peux quand même aller jusqu'à une salle et m'asseoir devant un écran."
    nyra raison "Tu t'es évanoui hier et tu as encore eu un vertige ce matin. Je ne vais pas te laisser te balader seul comme si de rien n'était."
    noam determine "Je comprends, mais j'ai pas besoin que tout le monde décide à ma place de ce que je peux faire. Je vais bien, et je veux chercher moi-même."
    "Elle reste devant moi un instant."
    nyra raison "Très bien. Tu t'assieds en arrivant. Si ça recommence, tu m'appelles immédiatement, pas quand tu auras fini tes recherches."
    noam neutre "D'accord. Je te le promets."
    nyra neutre "Je compte sur toi."
    $ hideGroup()
    $ kd_secondary_music_end()
    return
label KD_ROUTE_J12_SAEL:
    $ kd_secondary_music_begin()
    $ j12011_sael_route_seen = True
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    $ kd_music_cue(audio.music_friendship_01, fadein=1.0, fadeout=0.7)
    $ showGroup([("sael", "neutre", 0.35), ("noam", "fatigue", 0.65)])
    sael neutre "Bonjour, Noam. Comment tu te sens aujourd'hui ?"
    noam sourire "Beaucoup mieux. J'ai encore un peu la tête lourde, mais je tiens debout sans problème."
    "Elle s'approche et pose rapidement sa main sur mon front."
    sael reflechit "Tu n'as plus l'air d'avoir de fièvre. Tant mieux. Tu vas manger ?"
    noam neutre "Oui, je vais à la cafétéria."
    sael neutre "Très bien. Pense à boire régulièrement, et ne force pas si tu te sens fatigué."
    noam sourire "Promis. Merci, Sael."
    $ hideGroup()
    $ kd_secondary_music_end()
    return
label KD_ROUTE_J12_JULIAN:
    $ kd_secondary_music_begin()
    $ j12011_julian_route_seen = True
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    $ kd_music_cue(audio.music_comedy_01, fadein=1.0, fadeout=0.7)
    $ showGroup([("julian", "sourire", 0.35), ("noam", "fatigue", 0.65)])
    julian sourire "Ah, Noam ! Tu tombes bien. J'ai réfléchi à ce qu'on pourrait dire pour que le vote se passe un peu mieux cette fois. Si ça commence à dégénérer, je pense que je devrais prendre la parole assez tôt."
    noam taquin "Tu te vois encore en sauveur du vote, toi ? Ton talent pour les tirades va pas nous sauver à chaque fois, tu sais."
    julian agace "Je ne parle pas de faire une tirade ! Enfin... Ça dépendra de ce que les autres auront à dire."
    noam sourire "C'est bien ce que je dis."
    julian hesitation "Bon, plus sérieusement, tu crois qu'on va réussir à se mettre d'accord aujourd'hui ? J'ai pas envie que ça finisse comme la dernière fois."
    noam reflexion "J'en sais rien. On verra ce qu'ils en pensent."
    julian neutre "Oui. Allez, viens, on va être en retard."
    $ hideGroup()
    $ kd_secondary_music_end()
    return
