# J15 — Le prix de la transparence.
# Branche gratuite : refus de l'ouverture d'ARCHIVE, puis Les Dévorés.
# Kael est absent du débat et n'est jamais rencontré après la bifurcation.
default j15_archives_open = None
default j15_vote_refuted = False
default j15_vote_choice = None
default j15_vote_shared_provisions = False
default j15_vote_completed = False

init python:
    refutation_register(
        "j15_archive_privacy", title=_("ARCHIVE — LE PRIX DE LA TRANSPARENCE"), bg="bg_conclave",
        statements=[
            ("julian", "sourire", _("Nous pourrions enfin vérifier [[les décisions de Kami]] !")),
            ("tomas", "raison", _("Nous aurions accès aux [[rapports dont nous ne connaissons aujourd'hui que le résumé]].")),
            ("ryn", "agace", _("Si on avait pu lire [[le dossier personnel de Noam]] hier, on aurait peut-être compris ce qui lui arrivait.")),
            ("iris", "raison", _("Elen n'a même pas envie de nous dire ce qu'elle a demandé à Goumi.")),
            ("julian", "determine", _("Kami possède déjà ces données. [[Ses sanctions restent les mêmes]].")),
            ("julian", "determine", _("[[Personne n'obtiendra de nouveau moyen de pression sur les autres]].")),
            ("nyra", "raison", _("Le texte concerne toutes les informations détenues par ARCHIVE.")),
        ],
        fragments=[
            ("p5_transparence", _("Transparence publique")),
            ("p5_donnees_privees", _("Toutes les informations — données privées")),
            ("p5_validation", _("Commandement V")),
            ("p5_index_complet", _("Synchronisation des index")),
        ],
        solution={(5, 0): "p5_donnees_privees"},
        miss={
            "default": _("Il faut montrer ce que les citoyens pourraient apprendre les uns sur les autres, pas seulement sur Kami."),
        },
        lives=3, line_time=7.0,
    )

label j15_vote_archive_begin:
    $ kd_direct.end(restore=False)
    $ release_cam(t=0.0)
    $ current_day = 15
    $ day_id = 15
    $ current_period = "Après-midi"
    $ j15_archives_open = None
    $ j15_vote_refuted = False
    $ j15_vote_choice = None
    $ j15_vote_shared_provisions = False
    $ j15_vote_completed = False
    $ roadmap_complete("critical_choice_j15_vote")
    $ roadmap_set_current("j15_archive_debate")
    $ unlock_dossier_chapter(5)
    $ unlock_dossier_prop("p5_vote_archive")
    $ unlock_dossier_arg("p5_transparence")
    $ unlock_dossier_arg("p5_donnees_privees")
    $ unlock_dossier_arg("p5_validation")
    $ unlock_dossier_arg("p5_index_complet")
    scene couloir_cafeteria at adaptive_fullscreen
    $ showGroup([("noam", "fatigue", .22), ("iris", "inquiet", .48), ("nyra", "raison", .76)], instant=True)
    noam fatigue "Bon. Je viens avec vous. Mais laissez-moi prévenir Kael avant qu'il m'attende pour rien."
    nyra raison "Très bien. On se retrouve au Conclave."
    iris neutre "Je t'attends, moi."
    $ hideGroup()
    call messenger_play("kael", "kael", [
        ("noam", "Je vais finalement au vote. Désolé de te prévenir maintenant."),
        ("kael", "Ah. D'accord. Je vais essayer sans toi."),
        ("noam", "Tu pourras regarder pour le dessin si tu as le temps ?"),
        ("kael", "Si j'y arrive. Je te promets rien."),
        ("noam", "Merci."),
    ]) from _call_j15_archive_message
    "Je garde ma tablette en main un moment. Kael ne m'en veut pas ouvertement, mais j'aurais pu le prévenir plus tôt."
    $ showGroup([("iris", "neutre", .33), ("noam", "fatigue", .71)], instant=True)
    iris "Tu viens ?"
    noam "Ouais. Je sais même pas encore pour quoi je vais voter."
    iris raison "C'est pas grave. Moi non plus, j'ai pas envie de décider avant d'avoir entendu tout le monde."
    "Elle attend que je range ma tablette avant de repartir."
    $ hideGroup()
    $ kd_polish_reset()
    $ corridor_current = "dortoir"
    call PLAY_DOOR_OPEN(renpy.displayable("bg_conclave")) from _call_j15_archive_conclave_door
    $ scripted_room_current = "conclave"
    scene bg_conclave at adaptive_fullscreen
    call trial_intro(subtitle=_("JOUR [current_day]")) from _call_j15_archive_trial_intro
    $ release_cam(t=0.0)
    $ showGroup([("mara", "neutre"), ("elias", "fatigue"), ("elen", "neutre"), ("tomas", "reflexion"), ("iris", "neutre"), ("julian", "sourire"), ("noam", "fatigue"), ("ryn", "agace"), ("sael", "neutre"), ("lysa", "blase"), ("nyra", "raison")], instant=True)
    with dissolve
    play music audio.music_politics fadein 1.0 fadeout .6
    $ kd_direct.begin("debate", auto=True)
    $ kd_direct.shot("wide", hold=0)
    "Onze représentants. Je reconnais la place de Kael avant même de reconnaître les visages."
    julian sourire "Messieurs, mesdames ! Si nous parvenons à ouvrir ARCHIVE aujourd'hui, je vous offre à tous une lecture publique de mon dossier."
    lysa blase "Non merci."
    julian surpris "Je n'ai même pas précisé le contenu !"
    lysa raison "C'est bien pour ça."
    mara agace "Tu nous feras payer l'entrée, en plus."
    julian taquin "Pour toi, Mara, je ferai un tarif exceptionnel. Le double."
    elen joie "Moi j'aimerais bien le lire. Il y a des photos ?"
    julian reflexion "Je l'espère. Je suis certain qu'il existe des angles depuis lesquels je suis particulièrement convaincant."
    elias fatigue "Tu veux que je te trouve le dossier de ta caméra ?"
    julian rire "Ah ! Elias, voilà enfin quelqu'un qui comprend mes besoins."
    tomas agace "Vous pouvez attendre qu'on ait le texte ?"
    ryn agace "Il manque Kael, encore. On sait s'il vient ?"
    $ kd_direct.shot("medium", "noam", hold=0)
    noam fatigue "Non. Je l'ai prévenu que je venais ici."
    ryn raison "Et il a dit quoi ?"
    noam agace "Qu'il allait se débrouiller sans moi. Tu veux lire ses messages aussi ?"
    iris agace "Noam..."
    ryn colere "J'ai posé une question !"
    $ kd_direct.shot("medium", "nyra", hold=0)
    nyra raison "Il est absent. Son bulletin sera compté comme une abstention. Ça ne nous empêche pas de voter."
    mara raison "Voilà. Maintenant, si on pouvait arrêter de parler de Kael toutes les fois où il est pas là..."
    elen surpris "Attendez, j'ai le texte du vote précédent. C'est normal ?"
    tomas raison "Non. Il faut que tu quittes la page, pas que tu fermes ta tablette."
    elen colere "Mais j'ai quitté la page !"
    elias reflexion "Tu m'as montré le même truc hier. C'est l'onglet du dessous."
    elen neutre "Ah ! Merci."
    julian sourire "Je suis profondément ému de constater que nous sommes techniquement prêts."
    $ kd_direct.end(restore=False)
    $ release_cam(t=0.0)
    $ hideGroup()
    play sound sfx_announce
    show screen kami_broadcast_ui
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Bonjour à mes onze représentants présents ! Le douzième a apparemment trouvé une occupation plus intéressante."
    kami "Cinquième scrutin. Rendre consultables par tous les citoyens toutes les informations détenues par ARCHIVE."
    kami "Le Commandement V impose actuellement la validation d'ARCHIVE pour toute information diffusée. Vous connaissez le règlement : au moins un suffrage favorable et aucun suffrage défavorable."
    kami "Vous pouvez commencer. Ne vous pressez pas trop, j'adore quand vous vous disputez pour des choses dont vous ne connaissez pas encore le contenu."
    hide screen kami_broadcast_ui
    $ release_cam(t=0.0)
    scene bg_conclave at adaptive_fullscreen
    $ showGroup([("mara", "neutre"), ("elias", "fatigue"), ("elen", "neutre"), ("tomas", "reflexion"), ("iris", "neutre"), ("julian", "sourire"), ("noam", "fatigue"), ("ryn", "agace"), ("sael", "neutre"), ("lysa", "blase"), ("nyra", "raison")], instant=True)
    with dissolve
    $ kd_direct.begin("debate", auto=True)
    $ kd_direct.shot("wide", hold=0)
    pause .25
    $ kd_direct.shot("medium", "julian", hold=0)
    julian determine "Je voudrais que vous vous imaginiez deux minutes à la place d'une personne dont le frère a disparu à la frontière. Pas de corps, pas de rapport complet, juste une notification. Vous iriez demander des explications à qui ? À la personne qui a décidé que vous n'aviez pas le droit de les lire ?"
    ryn raison "C'est exactement ça. Y a des familles chez moi qui ont même pas pu savoir où on avait emmené leurs gosses."
    sael raison "Ryn, je ne conteste pas ce que tu dis. Mais il y a aussi des familles de Gardiens auxquelles on a donné des explications différentes. J'aimerais qu'on puisse enfin comparer les rapports."
    ryn agace "Ah bah oui, évidemment, les Gardiens..."
    mara agace "Oh, non. Ne recommencez pas."
    sael colere "Laisse-moi au moins terminer avant de décider que tu n'es pas d'accord !"
    ryn colere "Mais je suis d'accord ! Je veux les rapports aussi !"
    julian sourire "Splendide ! Nous venons d'assister à une dispute entre deux personnes qui souhaitent la même chose. Il s'agit, mes amis, d'un progrès historique."
    lysa blase "Tu vas pouvoir le mettre sur ton CV."
    tomas raison "J'ai demandé un rapport sur la distribution à Harmonie avant de venir ici. On m'a donné trois paragraphes. Il y avait une référence à un tableau que j'avais justement demandé à consulter."
    elias reflexion "T'as essayé de chercher le numéro du tableau plutôt que celui du rapport ?"
    tomas surpris "Non. Pourquoi ?"
    elias raison "Parce que je peux retrouver un plan de montage de la même façon dans les fiches de maintenance. Quand le document entier est inaccessible, parfois la pièce jointe a sa propre référence."
    tomas reflexion "Tu me montreras après ?"
    julian agace "Vous êtes merveilleux. À peine a-t-on envisagé de libérer l'information que vous essayez déjà de trouver comment contourner sa rétention."
    elen inquiet "Moi, je voudrais retrouver une dame que j'ai vue dans un reportage sur les campements. Elle avait un petit garçon qui portait une veste beaucoup trop grande. J'ai cherché dans les rapports, j'ai trouvé plein de chiffres, mais je sais même pas si elle est arrivée quelque part."
    ryn fatigue "Tu pourras pas la retrouver avec juste ça."
    elen triste "Je sais bien ! Mais si j'ai d'autres informations, je peux peut-être essayer."
    iris reflexion "Et si cette dame n'a pas envie d'être retrouvée ?"
    elen surpris "Ah ?"
    iris raison "Je veux dire, par toi ou par n'importe qui d'autre. Tu ne sais pas de quoi elle essaie de s'éloigner."
    elen inquiet "Je voulais juste savoir si elle allait bien."
    iris neutre "Je sais. C'est pas contre toi."
    julian determine "C'est précisément le genre de démarche que nous pourrions rendre possible. Nous avons tous des questions auxquelles nous sommes incapables de répondre."
    nyra raison "Je vais te poser une question, Julian. Est-ce que tu as lu la formulation jusqu'au dernier mot ?"
    julian reflexion "Je n'en ai pas trouvé de particulièrement mystérieux."
    nyra raison "Alors lis-la."
    julian agace "« Rendre consultables par tous les citoyens toutes les informations détenues par ARCHIVE. » Voilà. J'espère que l'interprétation était suffisamment captivante."
    lysa reflexion "Toutes."
    tomas raison "Oui. C'est ce qui est écrit."
    mara raison "Quoi, toutes ? Même ce qu'ils gardent sur nous ?"
    nyra raison "Le texte ne distingue rien. Les décisions administratives, les données individuelles, les rapports qui ne sont pas diffusés."
    elen inquiet "Et ce qu'on a demandé à Goumi ?"
    elias reflexion "Je ne sais pas si Goumi transmet ses conversations à ARCHIVE."
    elen colere "Mais tu peux pas vérifier ?"
    elias fatigue "Si j'avais accès à ce qu'il transmet, j'aurais pas besoin de votre vote."
    julian sourire "Je te rassure, Elen. Il existe probablement des secrets bien plus passionnants que les tiens."
    elen colere "T'en sais rien !"
    pause .3
    mara rire "Ah ! Là, pour le coup, je suis curieuse."
    elen colere "Mais vous allez arrêter ?!"
    noam neutre "Mara, tu viens de voter pour consulter le dossier d'Elen avec ta tête."
    mara raison "J'ai rien voté du tout !"
    $ kd_direct.shot("wide", hold=0)
    "Ça rigole autour de la table. Iris, elle, n'a pas souri."
    iris raison "On est tous en train de faire exactement ce que le texte nous permettrait de faire."
    julian reflexion "Pardon ?"
    iris raison "Elen nous a dit qu'elle avait posé des questions à Goumi. Elle a refusé de nous dire lesquelles. Et la première chose qu'on a faite, c'est essayer de savoir ce qu'elle cachait."
    mara fatigue "C'était une blague, Iris."
    iris raison "Oui. Mais j'aurais pu aller les lire si elles avaient été accessibles."
    elen reflexion "Et vous auriez vu que je lui avais demandé comment on faisait une tresse toute seule. Enfin, entre autres."
    lysa blase "Tu vois, Mara, on a enfin percé le secret du siècle."
    mara sourire "Laisse, je suis déçue."
    elen colere "J'avais pas dit que c'était le truc que je voulais pas vous raconter !"
    julian rire "Elen, je t'en prie. Ne prive pas ton public de ce nouvel épisode."
    nyra raison "Julian, tu es en train de défendre le texte ou de démontrer son problème ?"
    julian agace "Je défends le principe ! Kami sait déjà tout ce qu'il y a dans ARCHIVE. C'est elle qui juge et sanctionne. Si nous avons le droit de regarder ses fichiers, son monopole sur l'information disparaît. Ses sanctions, elles, ne changent pas."
    tomas raison "C'est exact sur les sanctions."
    sael raison "Et ça pourrait permettre de prouver qu'un rapport a été falsifié, si les éléments qui le contredisent sont accessibles."
    noam reflexion "Mais ce que quelqu'un fait d'une information, c'est pas nécessairement une sanction de Kami."
    ryn raison "Ça dépend de ce qu'il trouve."
    noam reflexion "Quoi ?"
    ryn agace "Bah regarde hier. Si on avait pu lire ton dossier, on aurait peut-être compris ce qui t'arrivait avant que tout le monde se foute sur la gueule."
    $ kd_direct.shot("close", "noam", hold=0)
    noam surpris "Tu veux dire mon dossier personnel ?"
    ryn raison "Oui. Tes antécédents, les trucs que Kami a enregistrés. Enfin, ce qu'il y a dedans, j'en sais rien."
    iris colere "Ryn !"
    ryn colere "Quoi ?! J'essaye de donner un exemple !"
    sael reflexion "Il est vrai qu'on aurait peut-être pu vérifier certaines choses avant de lui poser des questions."
    noam colere "Attends, Sael. T'aurais vraiment fait ça ?"
    sael inquiet "J'ai dit « peut-être ». Je ne sais pas ce qu'il y aurait eu à vérifier."
    mara agace "Mais pourquoi vous reparlez encore du sel ?!"
    ryn colere "Parce que je peux enfin expliquer pourquoi j'aurais préféré avoir des informations plutôt que de me prendre un coup !"
    call reactions([("iris","colere"),("noam","inquiet"),("sael","inquiet")]) from _call_j15_archive_personal_reactions
    $ kd_direct.shot("medium", "julian", hold=0)
    julian determine "Voilà une application concrète de ce texte ! Ce que Ryn décrit est justement la possibilité de partir de faits, et non de soupçons."
    noam colere "Non, attends."
    julian agace "Je termine ! Kami possédait déjà ces informations hier, Noam. Ses sanctions ne changent pas. Personne n'obtiendra de nouveau moyen de pression sur les autres."
    pause .35
    $ kd_direct.shot("close", "noam", hold=0)
    think "Il vient de dire que rien ne changeait entre nous. Pourtant, Ryn nous explique précisément ce qu'il aurait fait avec une information qu'il ne pouvait pas obtenir."
    think "Il faut que je l'arrête. Maintenant."
    $ kd_direct.end(restore=False)
    $ release_cam(t=0.0)
    $ hideGroup()
    jump j15_vote_archive_refutation


label j15_vote_archive_refutation:
    $ kd_polish_reset()
    $ release_cam(t=0.0)
    $ kd_music_cue(kd_ost("music_refutation", "music_politics"), fadein=.35, fadeout=.4)
    call refutation_run("j15_archive_privacy") from _call_j15_archive_refutation
    $ j15_vote_refuted = isinstance(_return, (tuple, list)) and _return[0] == "success"
    if not j15_vote_refuted:
        $ kd_polish_reset()
        $ release_cam(t=0.0)
        scene bg_conclave at adaptive_fullscreen
        $ showGroup([("noam", "reflexion", .30), ("nyra", "raison", .70)], instant=True)
        nyra raison "Noam. Ne confonds pas le droit de consulter les décisions de Kami avec l'accès au dossier de ton voisin. C'est cette distinction qu'il faut établir."
        $ hideGroup()
        menu:
            "Reprendre la réfutation":
                jump j15_vote_archive_refutation
            "Répondre sans chronomètre":
                jump j15_vote_archive_accessible
    jump j15_vote_archive_response

label j15_vote_archive_accessible:
    menu:
        "Quelle preuve contredit Julian ?"
        "Toutes les informations, y compris les données privées.":
            $ j15_vote_refuted = True
            jump j15_vote_archive_response
        "Le Commandement V, qui impose la validation des informations.":
            think "Ça explique le régime actuel, pas ce que chacun pourrait apprendre sur son voisin."
            jump j15_vote_archive_accessible
        "La synchronisation des index pendant le vote.":
            think "Ça concerne l'accès technique, pas les conséquences de l'amendement."
            jump j15_vote_archive_accessible

label j15_vote_archive_response:
    $ kd_polish_reset()
    $ release_cam(t=0.0)
    scene bg_conclave at adaptive_fullscreen
    $ showGroup([("mara", "neutre"), ("elias", "fatigue"), ("elen", "neutre"), ("tomas", "reflexion"), ("iris", "neutre"), ("julian", "sourire"), ("noam", "fatigue"), ("ryn", "agace"), ("sael", "neutre"), ("lysa", "blase"), ("nyra", "raison")], instant=True)
    with dissolve
    $ kd_direct.begin("confrontation", auto=True)
    $ kd_direct.shot("close", "noam", hold=0)
    call play_noam_interupt from _call_j15_archive_noam_objection
    $ kd_music_cue(kd_ost("music_politics", "music_politics"), fadein=.35, fadeout=.4)
    $ kd_direct.shot("close", "noam", hold=0)
    noam determine "Attends, Julian ! Tu viens de dire que personne n'obtiendra de nouveau moyen de pression. Mais Ryn vient de dire ce qu'il aurait fait de mon dossier s'il avait pu le lire !"
    julian reflexion "Il aurait peut-être compris ce qui t'arrivait."
    noam colere "Il y avait pas besoin de mon dossier pour comprendre que j'avais envie qu'il me lâche !"
    ryn colere "Oh, ça va. Je t'ai dit que je voulais savoir ce que t'avais !"
    noam colere "Et si t'avais trouvé un truc qui te paraissait suspect, t'aurais fait quoi ? Tu m'aurais laissé sortir ?"
    ryn agace "Ça dépend !"
    pause .3
    call cutin("noam", _("ÇA DÉPEND ?"), expr="colere") from _call_j15_archive_noam_cutin
    $ kd_direct.shot("close", "noam", hold=0)
    noam colere "Mais c'est MON dossier ! Et c'est toi qui vas décider, en le lisant, si j'ai le droit de m'en aller ?!"
    ryn colere "T'es en train de me faire dire n'importe quoi !"
    iris colere "C'est toi qui viens de lui répondre, Ryn !"
    sael colere "Attendez. On a vraiment l'intention de remettre tout ce qui s'est passé hier sur la table ?"
    noam colere "Oui ! Parce que vous êtes en train de demander le droit de le faire à n'importe qui !"
    mara colere "Noam, arrête de gueuler ! Je t'entends depuis tout à l'heure !"
    noam agace "Bah écoute ce que je dis, alors !"
    mara colere "JE T'ÉCOUTE !"
    call reactions([("elen","inquiet"),("elias","surpris"),("tomas","inquiet")]) from _call_j15_archive_breakdown
    $ kd_direct.shot("wide", hold=0)
    "Pendant quelques secondes, plus personne ne s'écoute. Elias essaie de dire quelque chose ; Julian parle par-dessus lui. Ryn et Mara s'engueulent sur ce que je viens de dire."
    nyra colere "ASSEZ !"
    pause .45
    nyra raison "Ryn. Ce que tu aurais fait hier, tu ne le sais pas. Noam n'a pas à te montrer son dossier. Ce n'est pas négociable ici."
    ryn agace "J'ai compris."
    noam colere "Non, t'as pas compris !"
    iris raison "Noam. Laisse. Il a entendu."
    lysa raison "Et Julian, t'as toujours pas répondu à sa question."
    julian agace "Très bien ! Je retire l'affirmation. Certaines personnes pourront effectivement obtenir des informations qu'elles n'avaient pas. J'admets que ça change quelque chose. Mais en quoi est-ce suffisant pour renoncer à tous les autres renseignements ?"
    noam fatigue "J'en sais rien. C'est pas moi qui ai écrit ce texte."
    julian determine "Alors réponds à ceci. Si une famille a besoin d'un document pour prouver qu'un de ses membres a été injustement éliminé, tu voudrais le lui refuser parce que Ryn s'est mal comporté hier ?"
    noam colere "Mais non, putain !"
    sael raison "Julian, tu viens de réunir deux situations qui n'ont rien à voir."
    julian agace "C'est le texte qui les réunit, Sael. Pas moi !"
    pause .3
    tomas reflexion "Il a raison sur ça. On ne peut pas voter séparément sur les deux."
    elen inquiet "Attendez. Il suffirait pas de demander à la personne si elle est d'accord ? Si elle veut retrouver son frère, elle donne l'autorisation de lire son dossier."
    elias reflexion "S'il est mort, comment tu lui demandes ?"
    elen triste "Ah."
    mara raison "Et s'il est vivant et qu'il veut surtout pas qu'on le retrouve ?"
    ryn agace "On va pas passer notre vie à inventer des gens qui veulent pas qu'on les retrouve !"
    iris raison "Je peux t'en donner, des exemples. Des enfants dont les parents ne vivent plus ensemble, et à qui on demande de ne pas donner leur adresse à quelqu'un. Tu rends l'adresse accessible, et tu viens d'annuler tout ce qu'on fait pour les protéger."
    ryn fatigue "C'est pas ce que je veux, Iris."
    iris raison "Je sais. Ce que je veux savoir, c'est si le texte l'empêche."
    julian reflexion "Nous ne savons pas si ARCHIVE conserve ce type de renseignement."
    iris agace "Alors demande-lui !"
    tomas raison "Elle peut au moins nous dire s'il y a une exception pour les dossiers individuels."
    nyra raison "D'accord. Je lui transmets la question."
    julian fatigue "Très bien. Mais s'il vous plaît, une réponse. Pas un nouveau discours sur la définition de l'information."
    $ kd_direct.end(restore=False)
    $ release_cam(t=0.0)
    $ hideGroup()
    play sound sfx_announce
    show screen kami_broadcast_ui
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    $ bc_show("iris", "raison")
    iris raison "Kami, est-ce que les informations personnelles sur les enfants et leurs familles seraient consultables par n'importe qui ? Même si les gens concernés ne donnent pas leur accord ?"
    $ bc_hide()
    kami "L'amendement ne contient aucune exception pour les informations médicales ou celles des mineurs détenues par ARCHIVE."
    $ bc_show("iris", "inquiet")
    iris inquiet "Alors... est-ce qu'on peut ajouter une exception ? On ouvre les rapports sur tes décisions, mais pas les données personnelles. Ça nous éviterait de nous disputer sur un truc que personne ici ne veut."
    $ bc_hide()
    kami "Non. Vous ne pouvez pas réécrire aujourd'hui les propositions déposées le premier jour."
    $ bc_show("iris", "agace")
    iris agace "Même pas retirer une partie ? On est onze ici, on pourrait se mettre d'accord."
    $ bc_hide()
    kami "Vous votez sur le texte qui a été tiré au sort. Je vous rappelle que ce n'est pas moi qui l'ai rédigé."
    $ bc_show("iris", "colere")
    iris colere "Oui, bon, on a compris."
    $ bc_hide()
    hide screen kami_broadcast_ui
    $ release_cam(t=0.0)
    scene bg_conclave at adaptive_fullscreen
    $ showGroup([("mara", "neutre"), ("elias", "fatigue"), ("elen", "neutre"), ("tomas", "reflexion"), ("iris", "neutre"), ("julian", "sourire"), ("noam", "fatigue"), ("ryn", "agace"), ("sael", "neutre"), ("lysa", "blase"), ("nyra", "raison")], instant=True)
    with dissolve
    $ kd_direct.begin("debate", auto=True)
    $ kd_direct.shot("wide", hold=0)
    pause .45
    iris colere "C'est complètement con."
    elen surpris "Iris..."
    iris agace "Non, mais on pourrait tous être d'accord ! Il suffirait de changer trois mots ! On est onze à en parler, ça fait quoi si on les change ?"
    tomas fatigue "Ce n'est pas prévu. Les propositions ont été déposées le premier jour."
    iris colere "Je viens de l'entendre, Tomas !"
    julian fatigue "Alors il va falloir prendre une décision sur celle-ci."
    mara raison "Bon. Et toi, t'es prêt à ce qu'on lise les dossiers des gamins ?"
    julian agace "Non ! Et j'aimerais que tu arrêtes de me poser la question comme si j'allais personnellement les distribuer dans la rue."
    mara raison "Mais tu vas voter pour."
    julian determine "Oui. Je suis prêt à accepter ce risque parce que je ne veux pas que les personnes qui détiennent les informations soient aussi les seules à décider si nous avons le droit de savoir ce qu'elles ont fait."
    sael reflexion "Il est possible que ce soit la seule chance que nous ayons d'obtenir certains rapports."
    ryn raison "Et les gens dont vous parlez auront peut-être aussi accès à des choses qui peuvent les aider."
    iris fatigue "Peut-être."
    lysa reflexion "J'aimerais bien savoir un truc. Si on ouvre ARCHIVE, est-ce que quelqu'un peut encore choisir de pas lire les dossiers ?"
    tomas raison "Bien sûr. Le texte ne rend pas la consultation obligatoire."
    lysa blase "Non, je veux dire : est-ce que je peux empêcher les autres de me raconter ce qu'ils ont lu ?"
    elias reflexion "Ah."
    lysa raison "Parce que je connais des types qui vont venir me demander pourquoi j'ai fait un truc il y a trois ans. J'aurai rien demandé. Et ce sera à moi de leur expliquer que ça les regarde pas."
    julian fatigue "Oui. Tu n'auras aucun contrôle là-dessus."
    lysa neutre "D'accord. Au moins, c'est clair."
    elen inquiet "Et moi je peux quand même voter pour si je suis pas d'accord avec tout ?"
    nyra raison "Oui. Personne ne te demande d'approuver chaque conséquence du texte pour avoir le droit de voter."
    elen fatigue "C'est horrible comme choix."
    noam fatigue "Ouais."
    ryn agace "Et c'est mieux de laisser les gens sans réponse ? Je vous demande parce qu'à chaque fois que je parle de ceux qui ont disparu, on me répond avec autre chose."
    iris triste "Non. C'est pas mieux."
    ryn raison "Bah voilà."
    iris colere "Mais ça veut pas dire que c'est mieux non plus !"
    $ kd_direct.shot("close", "iris", hold=0)
    iris fatigue "J'étais venue pour voter pour. J'avais même préparé une liste de rapports que je voulais consulter en rentrant. Maintenant je sais plus. Je veux pas avoir à choisir entre deux trucs pareils."
    julian inquiet "Je ne peux pas t'enlever ce choix, Iris. Je peux seulement te dire pourquoi je vais faire le mien."
    iris triste "Je sais."
    tomas reflexion "Moi, je veux conserver les deux arguments dans mes notes. Pas seulement celui de la personne qui fera passer ou échouer le vote."
    mara agace "Si tu pouvais ne pas noter que j'ai gueulé pendant la moitié de la réunion..."
    tomas neutre "J'avais prévu de noter les arguments."
    lysa blase "Donc deux lignes pour Mara."
    mara colere "Oh, toi..."
    "Le rire d'Elen coupe Mara. Il ne dure pas longtemps."
    elen fatigue "Pardon. J'arrive même plus à réfléchir."
    elias fatigue "Moi non plus. On peut avoir une minute sans parler ?"
    julian neutre "Je ne pensais pas que ce serait toi qui demanderais une interruption à cette assemblée, mais je suis d'accord."
    nyra raison "Une minute. Puis on vote. Aucun de vous n'a à annoncer ce qu'il fera de son bulletin."
    $ kd_direct.shot("wide", hold=0)
    pause .65
    think "Je regarde Iris. Elle ne me regarde pas. Je pourrais encore lui demander ce qu'elle compte faire. Je n'en ai pas envie."
    think "Il n'y a pas de bonne réponse qui n'ait aucun prix. Et il va falloir appuyer sur un bouton."
    $ kd_direct.end(restore=False)
    $ release_cam(t=0.0)
    $ hideGroup()
    jump j15_vote_archive_ballot


label j15_vote_archive_ballot:
    $ kd_polish_reset()
    $ release_cam(t=0.0)
    $ vote_phase3_amendment_override = DOSSIER_PROPOSITIONS["p5_vote_archive"]["formulation"]
    $ vote_phase3_time_left = 10
    $ vote_phase3_hover_side = None
    $ vote_phase3_player_choice = None
    $ renpy.block_rollback()
    stop music fadeout .6
    scene black with dissolve
    $ _j15_ballot = renpy.call_screen("vote_screen")
    $ j15_vote_choice = _j15_ballot if _j15_ballot in ("pour", "contre", "abstention") else "abstention"
    # 9 autres présents pour ; Iris contre suite à la réfutation ; Kael absent.
    # Les noms ne sont jamais associés aux bulletins affichés.
    $ _j15_ballots = ["pour"] * 9 + ["contre", "abstention", j15_vote_choice]
    $ renpy.random.shuffle(_j15_ballots)
    $ vote_phase3_results = [("Bulletin %02d" % (i + 1), value) for i, value in enumerate(_j15_ballots)]
    $ vote_phase3_pending_votes = list(vote_phase3_results)
    $ vote_phase3_counts = {"pour": 0, "abstention": 0, "contre": 0}
    $ vote_phase3_current_name = ""
    $ vote_phase3_current_vote = None
    $ vote_phase3_tally_index = 0
    $ vote_phase3_tally_done = False
    $ kd_music_cue(kd_ost("music_refutation", "music_politics"), fadein=1.0, fadeout=.6)
    $ renpy.call_screen("vote_phase3_tally_screen")
    $ j15_archives_open = False
    $ amendement_passe = False
    $ vote_phase3_amendment_override = None
    $ roadmap_complete("j15_archive_debate")
    $ roadmap_set_current("j15_archive_rejected")
    stop music fadeout .5
    play sound sfx_announce
    show screen kami_broadcast_ui
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    kami "Et voilà ! Au moins un vote défavorable. L'amendement est rejeté. Les droits d'accès à ARCHIVE demeurent inchangés."
    kami "Merci pour votre participation. Vous pouvez disposer."
    hide screen kami_broadcast_ui
    $ release_cam(t=0.0)
    scene bg_conclave at adaptive_fullscreen
    $ showGroup([("mara", "neutre"), ("elias", "fatigue"), ("elen", "neutre"), ("tomas", "reflexion"), ("iris", "neutre"), ("julian", "sourire"), ("noam", "fatigue"), ("ryn", "agace"), ("sael", "neutre"), ("lysa", "blase"), ("nyra", "raison")], instant=True)
    with dissolve
    $ kd_direct.begin("debate", auto=True)
    julian agace "On y était presque. Je sais même pas quand on aura une autre occasion pareille."
    ryn colere "Bon, qui a voté contre ? On a passé une heure à discuter, j'aimerais au moins savoir qui nous a bloqués."
    nyra raison "Non. Les bulletins sont secrets. Si quelqu'un veut expliquer son vote, il le fera de lui-même. Je ne veux pas d'interrogatoire."
    tomas fatigue "On peut être déçus sans recommencer ce qui s'est passé après le dernier scrutin. Rentrez, on en reparlera quand on sera moins énervés."
    $ kd_direct.shot("close", "ryn", hold=0)
    ryn colere "Ne me dites pas qu'après tout ça on rentre chacun dans notre chambre comme si de rien n'était !"
    mara raison "Et tu veux faire quoi ? Refaire voter tout le monde jusqu'à ce que le résultat te plaise ?"
    ryn agace "J'ai pas dit ça."
    julian fatigue "Il y aura des gens à qui j'aurais vraiment aimé annoncer une autre nouvelle."
    tomas raison "Moi aussi."
    elen triste "On pourra leur expliquer pourquoi ça n'a pas marché ?"
    nyra raison "On leur expliquera ce qu'on a débattu. Pas qui a voté quoi."
    noam fatigue "J'aimerais bien qu'on arrête de chercher qui a fait perdre le vote."
    ryn colere "Bien sûr que toi, ça t'arrange !"
    noam colere "Mais tu veux vraiment recommencer ?!"
    iris colere "Ryn. Laisse-le."
    pause .4
    "Ryn sort sans nous répondre. Julian reste devant son terminal éteint."
    $ kd_direct.end(restore=False)
    $ release_cam(t=0.0)
    $ hideGroup()
    $ kd_polish_reset()
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_j15_archive_conclave_exit
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    "Je préfère ne pas traîner dans la salle. Je consulte l'heure, puis range ma tablette sans ouvrir la conversation avec Kael."
    "Je ne sais pas ce qu'il a trouvé. Après le débat, je n'ai plus envie de lui courir après pour lui demander des comptes."
    "Iris me rejoint dans le couloir."
    $ showGroup([("iris", "fatigue", .30), ("noam", "reflexion", .70)], instant=True)
    iris fatigue "Noam. T'as un moment ce soir ? J'aimerais qu'on parle, mais pas ici."
    noam "Ouais. Dans ma chambre ?"
    iris neutre "D'accord. Je vais d'abord passer dans ma chambre. Je te rejoins tout à l'heure."
    $ hideGroup()
    $ kd_polish_reset()
    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_j15_archive_room_door
    scene bg_chambre at adaptive_fullscreen with fade
    "Je rentre me reposer. J'ai encore des arguments qui tournent dans ma tête, mais pour une fois je n'ai pas perdu une partie de mon après-midi."
    jump j15_vote_archive_evening

label j15_vote_archive_evening:
    $ kd_direct.end(restore=False)
    $ release_cam(t=0.0)
    $ current_period = "Soir"
    scene bg_chambre at adaptive_fullscreen with fade
    play music audio.music_friendship_02 fadein 1.5 fadeout .6
    "Quelqu'un frappe à la porte. Je reconnais Iris avant même d'avoir fini de l'ouvrir."
    $ showGroup([("iris", "fatigue", .30), ("noam", "neutre", .70)], instant=True)
    iris fatigue "Je peux entrer ? J'ai pas envie que Ryn me tombe dessus."
    noam "Bien sûr. Assieds-toi."
    "Elle regarde le cache devant la caméra."
    iris "Ça enregistre encore le son, hein ?"
    noam "Ouais. Si tu veux, on parle doucement."
    iris fatigue "Tant pis. C'est moi qui ai voté contre."
    if j15_vote_choice == "contre":
        noam surpris "Toi aussi ?"
    else:
        noam surpris "Ah... C'était toi."
    iris fatigue "J'avais vraiment l'intention de voter pour, tu sais. Quand Ryn a parlé de ton dossier, j'ai eu envie de lui dire d'aller se faire foutre. Et après je me suis dit que j'aurais peut-être été curieuse, moi aussi, de lire des trucs sur les autres. Même si j'avais pas le droit de leur demander."
    noam reflexion "Sur moi ?"
    iris hesitation "Peut-être. J'en sais rien. C'est ça qui me plaît pas. J'ai pas envie qu'on devienne comme ça. Et je voudrais pas que quelqu'un puisse lire des trucs sur moi juste parce qu'il s'ennuie."
    iris fatigue "En même temps, j'arrête pas de penser aux familles dont Tomas parlait. Ça me paraît injuste de leur demander d'attendre encore."
    menu:
        "La rassurer.":
            noam raison "Tu les as pas condamnées à ne jamais savoir. Tu as refusé un texte qui mélangeait deux problèmes. C'est pas la même chose."
            iris fatigue "J'aimerais bien réussir à me le dire sans me sentir comme une merde."
        "Lui dire que le rejet a aussi un prix.":
            noam fatigue "Je comprends ton vote. Mais je pense aussi aux gens de Limen. On peut pas faire comme si le résultat n'avait aucune conséquence."
            iris raison "Je sais. C'est précisément pour ça que je voulais t'en parler."
        "Partager ses doutes.":
            noam fatigue "J'arrive pas à décider lequel des deux me paraît le pire. Tout savoir ou rester comme ça."
            iris neutre "Ouais. Au moins, on est deux."
    "Elle se frotte les yeux puis regarde les provisions sur mon bureau."
    iris surpris "Eh ben. T'as dévalisé la cafétéria ?"
    noam "Non, quelqu'un a laissé ça devant ma porte ce matin. Je sais même pas qui."
    iris reflexion "Un sac entier ?"
    noam "Ouais. Avec un mot pour me dire de rester tranquille."
    iris fatigue "Au moins quelqu'un a eu une façon moins débile de s'inquiéter pour toi."
    menu:
        "Partager les provisions avec Iris.":
            $ j15_vote_shared_provisions = True
            "Je prends deux paquets et lui en tends un."
            noam "Tiens. On peut manger ici si t'as pas envie de retourner là-bas."
            iris "T'es sûr ?"
            noam "Il y en a encore. Prends."
            "Elle finit par accepter. On ouvre les paquets et mange en parlant de tout sauf du vote."
        "Garder les provisions pour plus tard.":
            "Je referme le sac. J'ai encore ce drôle de sentiment de ne pas savoir d'où vient tout ça."
            noam "Je vais garder le reste pour demain. Désolé."
            iris neutre "Pas de souci. Je passerai prendre quelque chose en repartant."
    iris reflexion "Au fait, regarde. J’avais commencé à préparer un exercice pour les enfants avant de venir ici. Un petit débat. Si je leur propose d’ouvrir toutes les archives, tu crois qu’ils vont trouver le même problème que nous ?"
    noam neutre "Si tu leur dis qu’ils pourront lire les secrets de leurs copains, je pense qu’ils vont voter pour avant que tu termines ta phrase."
    iris sourire "C’est bien pour ça que je veux leur faire défendre l’autre avis après. Ils sont très forts pour se donner raison. Beaucoup moins pour essayer de comprendre celui qu’ils viennent d’engueuler."
    noam sourire "Tu veux venir leur donner des cours au Conclave ?"
    iris sourire "Non merci. J’ai déjà assez de boulot avec les vrais enfants."
    "Elle me montre quelques exemples sur sa tablette. On se dispute gentiment sur celui qui serait le plus drôle à proposer."
    iris fatigue "Tu sais ce qui me manque le plus ? Pouvoir rentrer chez moi sans avoir quelqu'un qui me demande ce que je compte faire le lendemain."
    noam "Moi, c'est Juliette qui me manque. Elle me demanderait la même chose, mais au moins ça me ferait plaisir."
    iris sourire "Tu vas avoir trente jours de retard dans ses histoires. Prépare-toi."
    noam sourire "Elle a déjà prévu de me raconter chaque journée, j'en suis sûr."
    "Je ris. Ça me fait bizarre de pouvoir finir une conversation sans avoir besoin de me défendre."
    iris neutre "Merci d'être venu au vote, au fait. Même si c'est pas la journée qu'on aurait voulue."
    noam "Merci d'être venue me voir."
    "Elle se lève et remet sa veste en place."
    iris "Allez. Dors un peu. On se voit demain."
    $ hideGroup()
    "Je referme la porte derrière elle et m'assieds sur mon lit. J'ai à peine commencé à retirer mes chaussures que ma tablette vibre."
    call messenger_play("nyra", "nyra", [
        ("nyra", "Tu es encore réveillé ?"),
        ("noam", "Oui. Quoi ?"),
        ("nyra", "Tu as mangé à la cafétéria ce soir ?"),
        ("noam", "Non, pourquoi ?"),
        ("nyra", "Goumi me donne des quantités qui ne correspondent pas à ce que j'avais prévu après la livraison d'hier."),
        ("noam", "Il manque des trucs ?"),
        ("nyra", "Je préfère vérifier avant de dire ça. Tu pourrais venir au stockage demain matin ? J'aimerais qu'on recompte à deux."),
        ("noam", "Oui, si tu veux. Tu me diras quand."),
        ("nyra", "Merci. Bonne nuit."),
        ("noam", "Bonne nuit."),
    ], objective_text="Lire les messages de Nyra") from _call_j15_archive_nyra_stock
    "Je repose ma tablette. Nyra avait déjà fait garder une portion pour moi hier. Je suppose qu'elle veut simplement s'assurer qu'on en a assez pour les prochains jours."
    stop music fadeout 2.0
    $ current_period = "Nuit"
    "Le sac est toujours sur mon bureau. Je le replie du mieux que je peux avant d'éteindre la lumière."
    "Demain, j'essaierai de savoir qui me l'a laissé."


    scene black with dissolve
    $ j15_vote_completed = True
    $ roadmap_complete("j15_archive_rejected")
    $ roadmap_complete("day_15_0_1_1_0")
    # Ne pas converger vers J16 de L'Origine : ce jour suppose l'ouverture d'ARCHIVE.
    $ devoures_provisions = 4 if j15_vote_shared_provisions else 6
    $ devoures_choice = "refuser"
    $ devoures_policy = "collectif"
    call end_day("16", sleeping=True) from _call_end_day_devoures_j15
    jump devoures_j16

screen j15_archive_end_preview():
    modal True
    zorder 250
    key "game_menu" action NullAction()
    add Solid("#030914")
    frame:
        align (.5, .5)
        xsize 1000
        padding (50, 42)
        background Solid("#102336")
        vbox:
            spacing 25
            text _("JOUR 15 — TERMINÉ") size 42 color "#91DDF3" xalign .5
            text _("Cette chronologie se poursuit désormais à partir du jour 16. Rechargez votre sauvegarde avant la fin de la journée pour continuer.") size 27 color "#E1EDF5" xmaximum 900
            textbutton _("RETOURNER AU MENU PRINCIPAL") style "kd_evolution_button" xalign .5 action MainMenu(confirm=False)
