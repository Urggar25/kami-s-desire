transform j13_observation_sunrise:
    matrixcolor TintMatrix("#aeb8cf") * SaturationMatrix(0.80) * BrightnessMatrix(-0.20)
    ease 4.0 matrixcolor TintMatrix("#fff8ed") * SaturationMatrix(1.02) * BrightnessMatrix(0.025)


label _13_0_1_1_0_REVEIL_CHAMBRE:
    $ succes_ch5_encounters = []
    $ succes_ch5_kael_j15 = False
    call show_chapter_title("Début du chapitre 5", "Chapitre 5 — Les apparences sont trompeuses") from _call_show_chapter_title_19

    $ cafeteria_food_level = "none"
    $ current_period = "Nuit"
    $ current_day = 13
    $ noam_has_juliette_drawing = False
    $ kd_polish_reset()
    $ kd_set_light("night")
    $ kd_set_sensory("fatigue")

    scene bg_cg012 at adaptive_fullscreen, kd_night_cg, kd_sensory_focus(5.0,1.3) with fade
    play sound sfx_metal_clank volume 0.6

    "Quelque chose vient de cogner contre mon bureau. J'ouvre les yeux et distingue une forme juste à côté de la lampe."

    call kd_vn_cg_impact("#dbe9ff")
    scene bg_cg032 at adaptive_fullscreen, kd_night_cg, kd_cg_frame(.54,.46,1.0,1.065,2.1) with dissolve
    $ unlock_gallery_image("bg_cg032")
    stop music fadeout 0.25

    noam panique "Hé ! Qu'est-ce que tu fais dans ma chambre ?!"
    robot "Bonjour. Je viens récupérer votre brouilleur."

    "Le robot tient le boîtier entre ses deux mains. Je me redresse tellement vite que j'en ai la tête qui tourne."

    noam colere "Repose ça ! Attends, pourquoi tu viens le chercher en pleine nuit ?"
    robot "Je dois récupérer les appareils de tous les représentants avant ce matin. Si vous souhaitez que je vous laisse dormir, le plus simple serait de me laisser finir."
    stop music fadeout .55
    noam inquiet "Le vote d'hier... Il a échoué ?"
    robot "L'unanimité n'a pas été atteinte."
    noam reflexion "Combien ont voté contre ?"

    if getattr(store, "j12011_wire_result", "security") == "security":
        robot "Une personne. Vous vous êtes abstenu."
    else:
        robot "Je ne suis pas autorisé à communiquer davantage d'informations sur le vote."

    noam inquiet "Et tu sais qui c'est ?"
    robot "Le scrutin est secret."
    noam agace "Oui, j'étais là quand on nous a expliqué les règles. Je te demande si toi, tu le sais."
    robot "Et je ne vous le dirai pas."

    show bg_cg032 at adaptive_fullscreen, kd_night_cg, kd_cg_frame(.58,.50,1.065,1.10,2.0)
    "Il range le brouilleur dans son compartiment. Je regarde mon bureau, puis le robot."

    noam inquiet "Kami peut nous voir, maintenant ?"
    robot "Il faudra encore quelques minutes pour que la surveillance soit complètement rétablie."
    noam desaccord "Attends, tu peux pas au moins me laisser le temps de m'habiller ?"
    robot "Je ne peux pas modifier mon programme d'intervention."
    noam agace "Tu sais quelle heure il est ? Je dormais !"
    robot "Vous n'êtes pas le premier à me le faire remarquer cette nuit."
    noam fatigue "Ben oui, forcément..."
    robot "Bonne fin de nuit."

    play sound "audio/sfx_door.mp3" volume .40
    "Il s'éloigne avec mon brouilleur. Je reste assis sur le lit le temps que la porte se referme."

    stop music fadeout 2.0
    scene chambre3 at adaptive_fullscreen, kd_cg_frame(.53,.55,1.0,1.065,2.0) with fade

    scene bg_chambre at adaptive_fullscreen with dissolve
    "Je consulte ma tablette. Il me restait encore largement de quoi dormir avant le réveil habituel. Je me recouche, ramène la couverture sur moi et ferme les yeux."

    pause 0.8

    "J'ai beau changer de position, je finis toujours par regarder du côté du bureau. Je me demande lequel d'entre eux a voté contre, et si j'aurais pu faire changer cette personne d'avis en restant dans la salle."
    "J'essaie de ne plus y penser. Au bout d'un moment, je réalise que je suis en train de serrer les dents."

    noam fatigue "Bon... Tant pis."

    "Je récupère mes vêtements et les emporte dans la salle de bain. Il n'y a jamais eu de brouilleur là-dedans ; je préfère quand même me changer derrière une porte fermée."

    scene black with dissolve
    pause 0.5
    "Je me passe un peu d'eau sur le visage et prends le temps de m'habiller. J'ai encore la marque de l'oreiller sur la joue."

    scene bg_chambre at adaptive_fullscreen with dissolve

    $ kd_set_sensory()
    "Je n'ai pas envie de rester ici jusqu'au matin. La salle d'observation devrait être vide à cette heure-ci, autant aller y faire un tour."

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir")
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    $ corridor_current = "dortoir"
    $ dortoir_lock = False
    call START_EXPLORATION_LIBRE("_13_0_1_1_0_OBSERVATION", title="Rejoindre la salle d'observation", destination_room="observation") from _call_nav_j13_observation


label _13_0_1_1_0_OBSERVATION:
    call MAYBE_PLAY_SCRIPTED_DOOR("observation", "bg_observation")
    scene bg_observation at adaptive_fullscreen, kd_cg_frame(.50,.40,1.0,1.035,3.0) with dissolve
    play music audio.music_sadness fadein 3.0 fadeout 0.6 volume 1.0 if_changed

    "Il n'y a personne devant les consoles. Je prends un siège près de la baie vitrée et m'y installe de travers, une jambe repliée sous l'autre."
    "Je n'avais encore jamais pris le temps de venir ici au milieu de la nuit. J'essaie de reconnaître les continents sur la partie éclairée de la Terre, mais je suis incapable de dire ce que je regarde."

    pause 1.0

    "Je reste là un bon moment. Lorsque le Soleil commence à apparaître derrière la Terre, je dois me décaler pour ne plus l'avoir en plein dans les yeux."

    window hide
    show expression "images/background/scene/observation1.png" as bg_observation at adaptive_fullscreen, j13_observation_sunrise, kd_cg_frame(.5,.38,1.0,1.05,4.0)
    pause 4.0
    $ current_period = "Matin"
    $ kd_set_light()
    show bg_observation at adaptive_fullscreen
    window show

    play sound sfx_announce
    show screen kami_broadcast_ui
    scene bg_diffusion_amour at adaptive_fullscreen with dissolve
    kami "Bonjour, mes adorables représentants ! J'espère que vous avez bien profité de votre dernière nuit à l'abri de mes regards."
    scene bg_diffusion_taquin at adaptive_fullscreen with Dissolve(.12)
    kami "La récupération des brouilleurs est terminée. Je vous remercie de votre coopération, surtout ceux qui ont essayé de retenir mes robots dans leur chambre."
    kami "Et pour les petits estomacs qui réclament déjà leur déjeuner, votre prochaine livraison est toujours prévue pour demain. Passez une excellente journée !"
    hide screen kami_broadcast_ui
    scene bg_observation at adaptive_fullscreen with dissolve

    "Je regarde l'heure sur ma tablette. D'habitude, je serais déjà en route pour la cafétéria. Je n'ai pas particulièrement faim."
    play sound "audio/sfx_door.mp3" volume .30
    "J'ai presque réussi à m'assoupir sur mon siège quand j'entends la porte s'ouvrir."

    $ showGroup([
        ("noam", "fatigue", 0.25),
        ("lysa", "neutre", 0.75),
    ])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("noam", "lysa", duration=.32)

    lysa surpris "Ah, t'es là ! Je commençais à me demander si tu t'étais enfermé dans ta chambre."
    noam calme "Non, je suis sorti cette nuit. J'arrivais plus à dormir."
    $ kd_direct.shot("medium", "lysa", hold=0)
    lysa reflechit "À cause du robot ? Le mien m'a fait un de ces boucans... J'ai dû allumer la lumière pour qu'il arrête de cogner dans mes affaires."
    noam fatigue "Il avait déjà pris le brouilleur quand j'ai ouvert les yeux."
    lysa "Le mien a eu la gentillesse de me demander de déplacer mon verre. C'était à moi de faire attention à ses mouvements, apparemment."

    $ kd_direct.two_shot("noam", "lysa", duration=.32)
    "Elle tire le siège d'à côté et le fait pivoter vers la vitre."

    lysa "Je peux m'asseoir ou tu voulais être tranquille ?"
    noam calme "Non, vas-y."
    $ kd_direct.shot("medium", "lysa", hold=0)
    lysa "Ça va ? Je t'ai pas vu à la cafétéria et Elen m'a demandé deux fois si j'avais de tes nouvelles. J'avais pas très envie d'aller frapper à ta porte si tu dormais."
    noam fatigue "J'aurais bien aimé dormir, ouais."




    "Elle regarde un moment dehors. Je me demande si elle est venue exprès pour me parler du vote."

    $ kd_direct.two_shot("noam", "lysa", duration=.32)
    lysa "Au fait, t'es là depuis combien de temps ?"
    noam "Je sais pas, deux heures, peut-être plus. J'ai vu le Soleil sortir de derrière la Terre."
    lysa "Et tu m'as pas réveillée ? Ça fait treize jours qu'on est là et je rate toujours le moment où on peut voir ça."
    noam "Tu voulais que je vienne frapper à ta porte au milieu de la nuit ?"
    lysa "Non, pas du tout. J'aurais probablement insulté la personne derrière la porte."
    noam "Voilà."
    lysa "La prochaine fois que je suis déjà réveillée, par contre, tu peux me prévenir."

    pause 0.5

    $ kd_direct.profile("intimate")
    $ kd_direct.shot("close", "lysa", hold=0)
    $ kd_listen("lysa", "noam", "hesitate")
    lysa inquiet "Hier, après ton départ, j'ai hésité à venir te voir. J'ai demandé à Iris si elle voulait y aller et finalement on s'est dit que t'avais peut-être vraiment besoin d'être seul."
    noam fatigue "J'ai pas fait grand-chose une fois rentré."
    lysa "J'ai surtout pas compris ce qui s'était passé. Tu discutais encore avec tout le monde normalement un peu avant, et puis t'as commencé à t'énerver contre Kael, Elias... Même quand Elen a voulu que tu te rassoies, tu voulais plus rien entendre."
    $ kd_direct.shot("close", "noam", hold=0)
    noam culpabilite "Je sais. J'aurais pas dû lui parler comme ça, à Kael. Ni à Elias."
    lysa "Je suis pas venue chercher des excuses pour eux, Noam. J'aimerais juste savoir ce qui t'a fait partir."
    noam hesitation "J'arrivais plus à suivre ce qu'on me disait. J'avais l'impression qu'à chaque fois que j'essayais d'expliquer un truc, quelqu'un me coupait pour me demander de prouver autre chose."
    noam inquiet "Et je les regardais tous en me demandant si l'un d'eux était au courant de ce qui m'arrivait. Je pouvais plus rester assis là."
    $ kd_direct.shot("medium", "lysa", hold=0)
    lysa reflechit "Oui... Ryn l'a assez mal pris, d'ailleurs. Quand t'as dit que ça pouvait être quelqu'un de la station, il a cru que tu parlais de lui."
    noam desaccord "Mais j'ai jamais dit que c'était Ryn !"
    lysa "Je sais. Je lui ai dit aussi, ça l'a pas beaucoup aidé."
    noam fatigue "Super."

    "Je déplie ma jambe. J'ai le pied complètement engourdi."

    $ kd_direct.two_shot("noam", "lysa", duration=.32)
    lysa "Tu veux toujours savoir qui a voté contre ?"
    noam "T'as une idée ?"
    lysa "J'en ai plusieurs, et elles changent dès que je repense à une discussion d'hier. Je vais pas t'en donner une juste pour que tu passes ta journée à surveiller quelqu'un."
    noam "C'est pas ce que j'allais faire."
    lysa "D'accord."

    "Je remets mon pied par terre et attends que les fourmillements passent."

    noam inquiet "Ce que j'arrive pas à comprendre, c'est les enregistrements. Kael, il avait des images bloquées. Moi, celles que je voulais ont été supprimées."
    $ kd_direct.shot("close", "lysa", hold=0)
    lysa reflechit "Oui, et j'aimerais bien savoir pourquoi. On a beau me dire que les caméras peuvent avoir des problèmes, elles fonctionnaient très bien pour nous filmer le reste du temps."
    noam "T'as trouvé ça bizarre aussi ?"
    lysa "Bah évidemment. Et la photo de Kael, ton dessin... J'ai essayé de comprendre ce que quelqu'un pouvait bien en faire, mais franchement, je vois pas."
    noam "On m'a pas pris ma tablette, ni mes vêtements. C'est un dessin de ma sœur, c'est tout."
    $ kd_direct.two_shot("noam", "lysa", duration=.32)
    lysa "Et Kael, c'était une photo de Léa. À moins de vouloir vous faire chier personnellement tous les deux, je vois pas l'intérêt. Même pour vous faire chier, y avait beaucoup plus simple."
    noam inquiet "Tu crois que c'était pour ça ?"
    lysa "J'en sais rien. Quand quelqu'un me fait un sale coup, en général je sais au moins avec qui je me suis disputée. Là, pourquoi vous deux ?"

    pause 0.5

    noam "Il manque aussi du matériel à l'atelier. Ça, je peux encore comprendre, quelqu'un pourrait en avoir besoin."
    lysa "Oui, mais je suis pas sûre que ce soit la même histoire. On a peut-être deux personnes qui font n'importe quoi ici et on essaie de tout mettre sur le dos d'une seule."
    noam "C'est possible."
    lysa inquiet "T'avais une piste, hier ? Une vraie. Pas juste quelqu'un qui t'a regardé de travers pendant la réunion."
    noam hesitation "Non. J'ai vu quelque chose dans les couloirs, et j'ai eu l'impression de reconnaître... Enfin, je préfère pas te dire un nom si je suis même pas sûr de ce que j'ai vu."
    lysa "D'accord. Tu peux me raconter le reste sans me dire à qui tu penses."
    $ kd_direct.shot("close", "noam", hold=0)
    $ kd_listen("noam", "lysa", "interest")
    noam inquiet "J'aimerais bien. Sauf que j'arrive même plus à savoir si je me souviens correctement de certaines choses."

    "Elle se penche pour poser ses coudes sur ses genoux."

    $ kd_direct.shot("medium", "lysa", hold=0)
    lysa "Tu pourrais noter les trucs dont t'es sûr, avec les dates si tu les as. Pas pour les montrer à tout le monde, juste pour toi. Hier, quand Elias t'a demandé l'heure, t'avais l'air de plus savoir de quel jour vous parliez."
    noam fatigue "J'avais plus le fichier sous la main. Je lui ai gueulé dessus alors qu'il essayait de chercher."
    lysa "Ouais, j'ai vu."
    noam "Il m'en veut ?"
    lysa "Il était pas content. Pour le reste, demande-lui un autre jour."

    $ kd_direct.shot("reaction", "noam", hold=0)
    "Je baisse les yeux vers ma tablette, sans l'allumer."

    $ kd_direct.two_shot("noam", "lysa", duration=.32)
    lysa "Et arrête de croire que parce que je te pose une question, je pense que t'inventes tout. Je crois que t'as vu quelque chose. Je sais juste pas quoi en faire, moi non plus."
    noam calme "Ça me fait du bien que tu me dises ça."

    pause 0.6

    lysa "Bon. Si tu te remets à gueuler sur tout le monde, je vais quand même te le dire."
    noam "Oui, je me doute."
    lysa "Tant mieux."
    $ kd_direct.profile("casual")
    $ kd_direct.shot("wide", hold=0)

    "Elle se retourne vers la Terre. Pendant un moment, on ne parle plus de la veille. Je lui montre la côte que j'essayais de reconnaître tout à l'heure."

    lysa reflechit "Ça, c'est sûrement une île."
    noam "C'est beaucoup trop grand pour une île."
    lysa "T'en sais rien, t'arrives même pas à me dire quel continent on regarde."
    noam "Et toi ?"
    lysa "Attends, on va vérifier."

    "Elle ouvre une carte sur sa tablette et se met à la faire tourner dans tous les sens. Je me rapproche pour regarder."

    lysa "Non, attends... J'ai perdu le truc que je voulais te montrer."
    noam "Tu veux que je le fasse ?"
    lysa "Non. Deux secondes."

    "On finit par abandonner. Lysa me raconte qu'elle a essayé de déplacer un fauteuil de la salle de repos la veille parce que quelqu'un l'avait placé pile sous une bouche d'aération. On discute de l'aménagement de la station, de ce qu'on changerait si on pouvait et des endroits où on a le moins envie de passer du temps."

    $ kd_direct.end()
    $ hideGroup()
    window hide
    scene bg_observation at adaptive_fullscreen with Fade(0.5, 0.4, 0.5)
    window show

    $ showGroup([
        ("noam", "neutre", 0.25),
        ("lysa", "neutre", 0.75),
    ])
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.two_shot("noam", "lysa", duration=.32)

    "Quand je regarde à nouveau ma tablette, il est presque midi."

    noam surpris "Ah merde, on est restés combien de temps ici ?"
    lysa "Fais voir... Ah oui, quand même."
    noam "Je vais aller voir ce qu'il y a à manger. J'ai rien pris ce matin."
    lysa "Il restait déjà presque rien quand je suis passée. Si tu trouves quelque chose, tant mieux."
    noam calme "Tu viens ?"
    lysa "Pas tout de suite. Je vais passer aux archives, j'ai laissé un truc là-bas."
    noam "D'accord. Merci d'être venue."
    lysa "De rien. À tout à l'heure."

    $ kd_direct.leave("lysa", fast=True)
    $ kd_direct.end()
    $ hideGroup()
    $ current_period = "Après-midi"
    jump _13_0_1_1_CAFETERIA


label _13_0_1_1_CAFETERIA:
    $ corridor_current = "observation"
    call START_EXPLORATION_LIBRE("_13_0_1_1_CAFETERIA_ARRIVEE", title="Rejoindre la cafétéria", destination_room="cafeteria") from _call_nav_j13_cafeteria


label _13_0_1_1_CAFETERIA_ARRIVEE:

    call MAYBE_PLAY_SCRIPTED_DOOR("cafeteria", "bg_cafeteria") from _call_MAYBE_PLAY_SCRIPTED_DOOR_69
    scene bg_cafeteria at adaptive_fullscreen with dissolve

    "Avant même d'avoir fait trois pas dans la cafétéria, j'entends quelqu'un sangloter."

    $ showGroup([
        ("noam", "inquiet", 0.00),
        ("mara", "agace", 0.17),
        ("elen", "triste", 0.35),
        ("iris", "inquiet", 0.55),
        ("julian", "hesitation", 0.75),
        ("sael", "mefiant", 0.92),
    ])
    $ kd_direct.begin("comedy", auto=False)
    $ kd_direct.two_shot("noam", "elen", duration=.32)

    "Elen est assise à une table, penchée en avant. Je laisse tomber l'idée de passer au comptoir et me précipite vers elle."

    $ kd_direct.shot("reaction", "noam", hold=0)
    noam panique "Elen ? Qu'est-ce qui se passe ? T'as mal quelque part ?"
    elen triste "Y en a pluuus..."
    noam inquiet "Hein ?"
    $ kd_direct.shot("medium", "elen", hold=0)
    elen triste "Y a plus rien à manger ! J'ai regardé partout, Goumi m'a dit qu'il restait rien et... et j'ai encore trop mangé !"
    elen triste "J'aurais pas dû reprendre de la nourriture hier soir, je savais qu'on était presque à court, mais j'avais faim et maintenant vous allez tous devoir attendre demain à cause de moi !"

    "Je tire une chaise pour m'asseoir près d'elle. Iris lui tend quelque chose pour s'essuyer le nez."

    $ kd_direct.two_shot("elen", "iris", duration=.32)
    iris inquiet "Elen, on a tous mangé. Tu n'as pas vidé les réserves à toi toute seule."
    elen triste "Mais t'en as pas repris, toi !"
    iris "Si. Avant-hier, même deux fois. Ça arrive."
    elen triste "C'était pas pareil !"

    "Elle essaie de se moucher et se remet à pleurer avant d'avoir terminé."

    $ kd_direct.shot("medium", "noam", hold=0)
    noam inquiet "Kami ? Tu peux nous dire ce qu'il reste exactement ? Même un paquet de biscuits ou quelque chose qu'on aurait oublié ?"

    $ kd_direct.end()
    $ hideGroup()
    play sound sfx_announce
    show screen kami_broadcast_ui
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Je viens de vérifier l'inventaire pour la quatrième fois, Noam. Il vous reste du café."
    $ bc_show("noam", "surpris", reaction="surprise")
    noam surpris "Et en nourriture ?"
    $ bc_hide()
    kami "Rien du tout. Mais vous avez suffisamment de café pour une tasse chacun. Ne vous battez pas, surtout."
    # Portrait déjà masqué avant la réponse de Kami.
    hide screen kami_broadcast_ui
    scene bg_cafeteria at adaptive_fullscreen with dissolve

    $ showGroup([
        ("noam", "hesitation", 0.00),
        ("mara", "agace", 0.17),
        ("elen", "triste", 0.35),
        ("iris", "inquiet", 0.55),
        ("julian", "hesitation", 0.75),
        ("sael", "mefiant", 0.92),
    ])
    $ kd_direct.begin("comedy", auto=False)
    $ kd_direct.shot("medium", "elen", hold=0)

    elen triste "Mais j'aime pas le cafééé !"

    with vpunch
    play music audio.music_sadness fadein 2.0 fadeout 0.6 volume 1.0 if_changed

    $ kd_direct.two_shot("elen", "iris", duration=.32)
    "Ses sanglots redoublent. Je regarde Iris, qui ne semble pas plus avancée que moi."

    noam hesitation "Tu pourrais mettre un peu de lait dedans..."
    iris desaccord "Il n'y a plus de lait, Noam."
    noam "Ah. Du sucre ?"
    elen triste "Même avec du sucre, c'est horrible !"
    julian blase "Je peux prendre le sien, si ça l'arrange."
    iris colere "Julian !"
    $ kd_direct.shot("medium", "julian", hold=0)
    julian hesitation "Quoi ? Je lui demande, je lui ai pas pris sa tasse."
    elen triste "Prends-le..."
    iris "Non, attends d'avoir arrêté de pleurer avant de donner quoi que ce soit."

    $ kd_direct.two_shot("julian", "iris", duration=.32)
    "Julian repousse sa chaise pour se lever, hésite en voyant Iris et se rassoit."

    sael raison "La livraison est demain. Il nous reste de l'eau, et on est tous capables de tenir jusque-là. Elen, bois un peu."
    elen "Je voulais faire des crêpes demain..."
    noam "Eh ben tu pourras en faire demain, non ?"
    elen triste "J'ai même pas fini la liste des ingrédients, je voulais demander à Kami si on pouvait en avoir d'autres..."
    iris "Tu feras ta liste plus tard. Tiens, prends ça."

    $ kd_direct.profile("confrontation")
    $ kd_direct.shot("medium", "mara", hold=0)
    stop music fadeout .50
    mara agace "Et moi, j'aurais bien aimé manger aujourd'hui. Mais apparemment il fallait aussi que je retrouve une caméra braquée sur mon lit en me réveillant."

    "Elle pose sa tasse sur la table et me regarde."

    $ kd_direct.two_shot("mara", "noam", duration=.32)
    mara colere "Ah oui, monsieur est de retour ! On s'est demandé si t'allais nous faire le même coup ce matin. Tu nous plantes en plein vote, tu disparais, et après c'est nous qui nous démerdons avec le résultat."
    noam fatigue "Mara, pas maintenant."
    mara colere "Ah non, tu vas pas me faire ça aussi aujourd'hui. J'ai faim, j'ai mal dormi et Kami peut me mater quand elle veut. J'aimerais bien que tu m'expliques ce que t'avais hier."
    noam hesitation "Je sais que je vous ai plantés. J'en suis désolé, mais..."
    mara "Mais quoi ? Tu peux au moins finir ta phrase ?"
    sael raison "Mara, laisse-le répondre."
    mara colere "C'est ce que j'essaie d'obtenir depuis tout à l'heure !"

    $ kd_direct.shot("wide", hold=0)
    "Elen a arrêté de se moucher. Tout le monde me regarde et je commence à regretter d'être venu."

    noam fatigue "J'ai déjà passé une partie de la matinée à en parler. Je sais que j'aurais dû rester jusqu'au vote, mais j'ai pas envie de recommencer ici."
    mara agace "Avec qui t'en as parlé ? Parce que nous, on était là aussi."
    $ kd_direct.two_shot("iris", "mara", duration=.32)
    iris colere "Ça suffit, Mara. Il vient de te dire qu'il ne veut pas en parler."
    mara "Je lui demande pas de me raconter son enfance !"
    iris desaccord "Eh bien tu lui demanderas une autre fois. Tu vois très bien qu'il a pas envie."

    $ kd_direct.shot("reaction", "mara", hold=0)
    "Mara récupère sa tasse. Elle souffle avant de la reposer."

    mara agace "Très bien. Qu'il vienne pas me demander de faire un effort la prochaine fois."

    $ kd_direct.end()
    call play_stat_dialogue("j13") from _call_play_stat_dialogue_12
    $ kd_direct.begin("debate", auto=False)
    $ kd_direct.shot("wide", hold=0)

    iris inquiet "Et concernant les caméras, y a un truc qui me gêne vraiment. C'est pas tant Kami qui peut me voir. Ça fait un an qu'on n'a plus vraiment d'intimité sur Terre, on le sait tous."
    iris desaccord "Mais ici, le Conclave est diffusé en direct. On parle pas simplement d'une IA qui surveille ce qu'on fait. Il y a des gens devant leurs écrans."
    $ kd_direct.shot("medium", "elen", hold=0)
    elen inquiet "Attends... Ils peuvent nous voir dans nos chambres ?"
    iris "Je sais pas quelles images Kami décide de diffuser. C'est justement ça qui m'inquiète."
    $ kd_direct.shot("medium", "julian", hold=0)
    julian reflexion "Le direct ne signifie pas que chaque caméra est diffusée en permanence."
    iris colere "J'ai pas dit ça ! Mais si elle veut montrer quelque chose, qui va l'en empêcher ? Je ne tiens pas à ce que des inconnus me regardent dormir, ou me changer."
    mara desaccord "Bah voilà. Merci."
    elen triste "Ils m'ont entendue pleurer, alors ?"
    noam hesitation "On sait pas, Elen. Iris vient de le dire."
    $ kd_direct.shot("reaction", "elen", hold=0)
    elen "J'avais même pas coiffé mes cheveux..."

    "Elle se remet à arranger sa frange, puis abandonne pour s'essuyer les joues."

    sael raison "Il faudra demander à Kami ce qu'elle compte diffuser. On devrait le faire ensemble, quand les autres seront là."
    $ kd_direct.shot("medium", "iris", hold=0)
    iris "Oui. Je veux une réponse un peu plus précise que ses plaisanteries habituelles."
    mara agace "Bonne chance."

    "Je reste encore un moment avec Elen, qui finit par boire un verre d'eau. Je n'ai toujours rien mangé et je ne suis plus certain qu'un café me fasse du bien avec le peu de sommeil que j'ai eu."

    $ kd_direct.shot("medium", "noam", hold=0)
    noam calme "Je vais remonter un peu. On se voit plus tard."
    elen inquiet "Tu vas dans ta chambre ?"
    noam "Oui. J'ai des trucs à ranger."
    elen "D'accord. À plus tard, alors."

    $ kd_direct.end()
    $ hideGroup()
    jump _13_0_1_1_DISCUSSION_ECOUTEE


label _13_0_1_1_DISCUSSION_ECOUTEE:

    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_cafeteria") from _call_MAYBE_PLAY_SCRIPTED_DOOR_70
    scene couloir_cafeteria at adaptive_fullscreen, kd_cg_frame(.53,.48,1.0,1.06,2.4) with dissolve

    "Je suis sur le point de tourner au prochain croisement quand j'entends Ryn prononcer mon nom. Je m'arrête avant de passer l'angle."

    stop music fadeout 1.0
    play music audio.music_suspicion fadein 1.3 fadeout 0.6 volume 0.5 if_changed

    ryn colere "Non, mais tu te souviens de ce qu'il nous a dit hier ? Il nous balance que ça pourrait être n'importe lequel d'entre nous et après il se casse. Et là on devrait faire comme si c'était normal ?"
    tomas inquiet "J'ai pas dit que c'était normal. J'ai juste dit qu'il avait l'air vraiment mal."
    stop music fadeout .60
    elias fatigue "Moi, j'ai pas envie de me faire engueuler la prochaine fois que je lui demande une précision. J'ai passé du temps sur ses enregistrements, hein. J'essayais de l'aider."
    tomas "Je sais, Elias."
    ryn agace "Au prochain vote, j'ai pas envie de devoir encore me demander s'il va rester dans la salle. S'il a des problèmes avec nous, qu'il vienne nous en parler avant."
    ryn "Sael m'a demandé s'il avait toujours été comme ça. Elle a déjà vu des gens revenir des zones mortes avec un comportement bizarre."
    tomas inquiet "Tu crois à ces histoires, toi ?"
    ryn "Non. Mais je sais ce que j'ai vu hier. Et j'aimerais bien savoir ce qui lui arrive."
    nyra raison "Sur ce point je suis d'accord. Mais il faudra aussi vérifier ce qu'il nous a dit."
    ryn surpris "T'es sérieuse ?"
    nyra "Les images supprimées et les affaires volées ne vont pas réapparaître parce qu'on est en colère contre lui."
    elias fatigue "Je les ai cherchées, ses images. Je lui ai dit que j'allais continuer, mais je peux pas lui sortir un enregistrement qui existe plus."
    nyra raison "Je ne te le reproche pas."
    ryn colere "Et pendant qu'on fait ça, on le laisse nous accuser tous ?"
    tomas hesitation "Ryn, je pense pas qu'il voulait..."
    ryn "Il l'a fait, Tomas ! J'étais assis à côté de toi !"
    tomas "Oui, d'accord."

    pause 0.5

    pause .3
    nyra "Je lui demanderai ce dont il se souvient quand il sera en état de répondre. En attendant, évitons de lui donner encore plus de raisons de se méfier de nous."
    elias fatigue "Franchement, moi je vais le laisser tranquille aujourd'hui."
    ryn agace "Ça me va très bien."

    show couloir_cafeteria at adaptive_fullscreen, kd_cg_frame(.50,.50,1.065,1.0,1.4)
    "Je pourrais aller leur dire que j'ai entendu. Je fais plutôt demi-tour, le temps qu'ils s'éloignent, puis je reprends le chemin de ma chambre sans les appeler."

    stop music fadeout 2.0
    jump _13_0_1_1_CHAMBRE_PAPIER


label _13_0_1_1_CHAMBRE_PAPIER:

    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_MAYBE_PLAY_SCRIPTED_DOOR_71
    scene chambre3 at adaptive_fullscreen, kd_cg_frame(.53,.55,1.0,1.055,2.0) with fade
    play music audio.music_mystery_02 fadein 2.5 fadeout 0.6 volume 1.0 if_changed

    "Je ferme la porte derrière moi. Le brouilleur n'est plus sur le bureau ; j'ai maintenant suffisamment de place pour y étaler mes affaires."
    play sound "audio/sfx_paper.mp3" volume .25
    "Je repense à ce que Lysa m'a proposé ce matin. Je récupère une feuille et commence à noter ce dont je me souviens, en laissant de la place entre chaque ligne."

    noam murmure "Le matériel de l'atelier, la photo de Léa, le dessin de Juliette..."

    $ investigation_add("materiel_technique_manquant", notify=False)
    $ investigation_add("photo_lea_disparue", notify=False)
    $ investigation_add("dessin_juliette_disparu", notify=False)

    "J'ajoute les enregistrements supprimés, puis je précise que ceux de Kael étaient bloqués. Je ne sais toujours pas si c'est lié."
    "Plus bas, je note ce que j'ai aperçu dans les couloirs et les moments où Kami ne pouvait pas nous surveiller. J'hésite un instant avant d'écrire que certains de mes souvenirs ne me paraissent pas fiables."

    $ investigation_add("silhouette_couloirs", notify=False)
    $ investigation_add("kami_hors_ligne", notify=False)

    "Je relis la liste. J'ai envie de mettre des noms à côté de certains événements, mais je n'en ai aucun dont je sois suffisamment sûr."

    $ investigation_refresh_hypotheses()

    "Je m'attarde sur la photo de Léa et le dessin de Juliette. Si quelqu'un cherchait juste à nous voler quelque chose, il aurait pu prendre tellement d'autres affaires."
    play sound "audio/sfx_paper.mp3" volume .35
    "Je récupère mon cahier noir pour y recopier les questions que j'aimerais poser à Kael. En tournant la troisième page, je m'arrête."

    stop music fadeout 0.2
    play sound "audio/sfx_audio_drop.wav"

    $ investigation_add("copie_dessin")

    "Je reconnais le dessin au dos de la feuille de Juliette, celui où elle s'était dessinée avec sa peluche. Sauf que la feuille qu'on m'a prise n'est pas là : quelqu'un l'a reproduit directement dans mon cahier."

    noam peur "Attends... quoi ?"

    "Je tourne les pages précédentes, puis les suivantes. J'essaie de me rappeler la dernière fois que j'ai ouvert ce cahier. Ça fait plusieurs jours."
    "Je reviens au dessin et approche le cahier de la lampe. Il y a de petites différences avec celui dont je me souviens."

    stop sound fadeout .25
    call j13_sept_differences_run from _call_j13_sept_differences
    scene chambre3 at adaptive_fullscreen with dissolve
    $ investigation_add("cicatrice_juliette")

    "Je regarde de nouveau son visage. Sous ses cheveux, il y a sa cicatrice."
    "Elle avait laissé sa cicatrice de côté quand elle s'était dessinée. Je lui avais demandé pourquoi, et elle m'avait répondu qu'elle préférait se dessiner comme avant de se faire mal."

    noam peur "Mais... comment ?"

    "Je cherche sur la page une annotation, une signature, n'importe quoi qui pourrait m'aider à comprendre qui a fait ça. Il n'y a rien."
    "Je n'ai jamais parlé de cette cicatrice à qui que ce soit au Conclave. Même si quelqu'un avait récupéré la feuille originale, la cicatrice n'y figurait pas."

    pause .35
    pause .45

    play sound "audio/sfx_beep.mp3" volume .20
    "Je prends ma tablette pour photographier la page. Je vérifie que la photo est bien enregistrée avant de refermer le cahier."
    "Je retourne m'asseoir au bord du lit avec le cahier sur les genoux. Je pense à Lysa, puis à la discussion que je viens d'entendre dans le couloir. J'aurais du mal à leur expliquer ça aujourd'hui."

    $ current_period = "Nuit"
    $ kd_set_light("night")
    scene bg_chambre at adaptive_fullscreen with fade

    "Je garde le cahier sous mon oreiller. Je suis tellement fatigué que je m'allonge sans même retirer mes vêtements."
    "Je finis par m'endormir, bien plus tard que je l'aurais voulu."

    $ kd_polish_reset()
    call end_day("14", sleeping=True) from _call_end_day_4
    jump _14_0_1_1_0_REVEIL_CHAMBRE
