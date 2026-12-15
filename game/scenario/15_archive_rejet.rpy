# J15 — Le prix de la transparence.
# Branche gratuite : refus de l'ouverture d'ARCHIVE, puis Les Dévorés.
# Kael est absent du débat et n'est jamais rencontré après la bifurcation.
default j15_archives_open = None
default j15_vote_refuted = False
default j15_vote_choice = None
default j15_vote_shared_provisions = False
default j15_vote_completed = False

init python:
    def j15_archive_cast():
        return [("mara","neutre"), ("elias","neutre"), ("elen","neutre"), ("tomas","reflexion"), ("iris","neutre"), ("julian","neutre"), ("noam","neutre"), ("ryn","neutre"), ("sael","calme"), ("lysa","blase"), ("nyra","raison")]

    # Plateau natif avec liste des présents explicite (Kael absent).
    def j15_trial_open(resume=False, establish=True):
        cast = j15_archive_cast()
        expressions = dict(cast)
        if resume:
            expressions.update({tag: expr for tag, expr in getattr(store, "kd_trial_exprs", {}).items() if tag in expressions})
        kd_direct.end(restore=False)
        release_cam(t=0.0)
        if getattr(persistent, "kd_trial_stage", True):
            trial_begin(cast=[tag for tag, expr in cast], establish=establish, expressions=expressions)
        else:
            showGroup([(tag, expressions[tag]) for tag, expr in cast], instant=True, layout="conclave")
            kd_direct.begin("debate", auto=True)

    def j15_trial_close():
        trial_end()
        kd_direct.end(restore=False)
        release_cam(t=0.0)
        hideGroup()

    def j15_trial_plan(kind, tag):
        if kd_trial_live():
            trial_shot(kind, tag)
        else:
            kd_direct.shot("close" if kind in ("close", "impact", "dutch") else "medium", tag, hold=0)

    def j15_trial_view(kind, tag=None, expression=None):
        if kd_trial_live():
            trial_view(kind, tag, expression)
        elif kind == "room":
            kd_direct.shot("wide", hold=0)
        elif tag and tag != "kami":
            kd_direct.shot("close" if kind == "close" else "medium", tag, hold=0)

    def j15_trial_reactions(items):
        if kd_trial_live():
            for tag, expr in items:
                if tag in store.kd_trial_cast and renpy.has_image("%s %s" % (tag, expr)):
                    store.kd_trial_exprs[tag] = expr

    def j15_trial_leave(tag):
        if kd_trial_live():
            trial_leave(tag)
        else:
            kd_direct.leave(tag, fast=True)

    refutation_register(
        "j15_archive_privacy", title=_("ARCHIVE — LE PRIX DE LA TRANSPARENCE"), bg="bg_conclave",
        statements=[
            ("julian", "sourire", _("Nous pourrions enfin vérifier [[les décisions de Kami]] !")),
            ("tomas", "raison", _("Nous aurions accès aux [[rapports dont nous ne connaissons aujourd'hui que le résumé]].")),
            ("ryn", "agace", _("Si on avait pu lire [[le dossier personnel de Noam]] hier, on aurait peut-être compris ce qui lui arrivait.")),
            ("julian", "determine", _("Kami possède déjà ces données. [[Ses sanctions restent les mêmes]].")),
            ("julian", "determine", _("[[Personne n'obtiendra de nouveau moyen de pression sur les autres]].")),
        ],
        fragments=[
            ("p5_transparence", _("Transparence publique")),
            ("p5_donnees_privees", _("Données privées : accès intégral")),
            ("p5_validation", _("Commandement V")),
            ("p5_index_complet", _("Synchronisation des index")),
        ],
        solution={(4, 0): "p5_donnees_privees"},
        miss={
            "default": _("Il faut montrer ce que les citoyens pourraient apprendre les uns sur les autres, pas seulement sur Kami."),
        },
        lives=3, line_time=7.0,
    )

label j15_vote_archive_begin:
    $ trial_end()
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
    "Je commence à écrire un autre message, mais je l'efface. Il m'a répondu. Je n'ai plus vraiment d'excuse pour lui faire perdre du temps."
    pause .4
    $ showGroup([("iris", "neutre", .33), ("noam", "fatigue", .71)], instant=True)
    iris inquiet "Tu viens ? Je peux t'attendre encore un peu, hein."
    noam hesitation "Non. Si je retourne le voir maintenant, on n'arrivera jamais à l'heure."
    noam neutre "Ouais. Je sais même pas encore pour quoi je vais voter."
    iris raison "C'est pas grave. Moi non plus, j'ai pas envie de décider avant d'avoir entendu tout le monde."
    "Elle attend que je range ma tablette avant de repartir."
    $ hideGroup()
    $ kd_polish_reset()
    $ corridor_current = "dortoir"
    call PLAY_DOOR_OPEN(renpy.displayable("bg_conclave")) from _call_j15_archive_conclave_door
    $ scripted_room_current = "conclave"
    scene bg_conclave at adaptive_fullscreen
    play music audio.music_politics fadein 1.0 fadeout .6
    call trial_intro(subtitle=_("JOUR [current_day]"), stage=False) from _call_j15_archive_trial_intro
    $ j15_trial_open()
    with dissolve
    "Je regarde les terminaux avant de rejoindre les autres. Celui de Kael est encore éteint."
    pause .55
    "Onze. Il ne viendra pas."
    $ j15_trial_plan("low", "julian")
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
    $ j15_trial_plan("medium", "noam")
    noam fatigue "Non. Je l'ai prévenu que je venais ici."
    ryn raison "Et il a dit quoi ?"
    noam agace "Qu'il allait se débrouiller sans moi. Tu veux lire ses messages aussi ?"
    iris agace "Noam..."
    ryn colere "J'ai posé une question !"
    $ j15_trial_plan("medium", "nyra")
    nyra raison "Il est absent. Son bulletin sera compté comme une abstention. Ça ne nous empêche pas de voter."
    mara raison "Voilà. Maintenant, si on pouvait arrêter de parler de Kael toutes les fois où il est pas là..."
    elen surpris "Attendez, j'ai le texte du vote précédent. C'est normal ?"
    tomas raison "Non. Il faut que tu quittes la page, pas que tu fermes ta tablette."
    elen colere "Mais j'ai quitté la page !"
    elias reflexion "Tu m'as montré le même truc hier. C'est l'onglet du dessous."
    elen neutre "Ah ! Merci."
    julian sourire "Je suis profondément ému de constater que nous sommes techniquement prêts."
    play sound sfx_announce
    if not kd_trial_live():
        $ j15_trial_close()
        show screen kami_broadcast_ui
    if not kd_trial_live():
        scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    $ trial_kami("professeur")
    kami "Bonjour à mes onze représentants présents ! Le douzième a apparemment trouvé une occupation plus intéressante."
    if not kd_trial_live():
        scene bg_diffusion_einstein at adaptive_fullscreen with dissolve
    $ trial_kami("einstein")
    kami "Cinquième scrutin. Rendre consultables par tous les citoyens {k}toutes les informations{/k} détenues par ARCHIVE."
    kami "Le Commandement V impose actuellement la validation d'ARCHIVE pour toute information diffusée. Vous connaissez le règlement : au moins un suffrage favorable et aucun suffrage défavorable."
    if not kd_trial_live():
        scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    $ trial_kami("taquin")
    kami "Vous pouvez commencer. Ne vous pressez pas trop, j'adore quand vous vous disputez pour des choses dont vous ne connaissez pas encore le contenu."
    if not kd_trial_live():
        hide screen kami_broadcast_ui
        scene bg_conclave at adaptive_fullscreen
        $ j15_trial_open(resume=True)
    pause .25
    $ j15_trial_plan("medium", "julian")
    julian determine "Je voudrais que vous vous imaginiez deux minutes à la place d'une personne dont le frère a disparu à la frontière. Pas de corps, pas de rapport complet, juste une notification. Vous iriez demander des explications à qui ? À la personne qui a décidé que vous n'aviez pas le droit de les lire ?"
    ryn raison "C'est exactement ça. Y a des familles chez moi qui ont même pas pu savoir où on avait emmené leurs gosses."
    sael raison "Ryn, je ne conteste pas ce que tu dis. Mais il y a aussi des familles de Gardiens auxquelles on a donné des explications différentes. J'aimerais qu'on puisse enfin comparer les rapports."
    ryn agace "Ah bah oui, évidemment, les Gardiens..."
    mara agace "Oh, non. Ne recommencez pas."
    $ j15_trial_plan("medium", "sael")
    sael colere "Laisse-moi au moins terminer avant de décider que tu n'es pas d'accord !"
    ryn colere "Mais je suis d'accord ! Je veux les rapports aussi !"
    julian joie "Attendez, attendez ! J'aimerais qu'on note la date. Ryn et Sael sont d'accord."
    sael fatigue "Ne fais pas de ça un événement."
    ryn fatigue "On peut revenir aux familles ?"
    lysa blase "Tu vas pouvoir le mettre sur ton CV."
    $ j15_trial_plan("medium_r", "tomas")
    tomas raison "J'ai demandé un rapport sur la distribution à Harmonie avant de venir ici. On m'a donné trois paragraphes. Il y avait une référence à un tableau que j'avais justement demandé à consulter."
    elias reflexion "T'as essayé de chercher le numéro du tableau plutôt que celui du rapport ?"
    tomas surpris "Non. Pourquoi ?"
    $ j15_trial_plan("medium_l", "elias")
    elias raison "Parce que je peux retrouver un plan de montage de la même façon dans les fiches de maintenance. Quand le document entier est inaccessible, parfois la pièce jointe a sa propre référence."
    tomas reflexion "Tu me montreras après ? Attends, je crois que je l'ai encore..."
    show screen j15_archive_document("rapport")
    "Il fait défiler le rapport avant d'agrandir une ligne. Le lien vers le tableau reste inaccessible."
    pause .45
    hide screen j15_archive_document
    elias raison "C'est ça, le numéro en bas. Note-le quelque part. Mais bon, rien ne dit que tu pourras l'ouvrir."
    julian agace "Vous êtes merveilleux. À peine a-t-on envisagé de libérer l'information que vous essayez déjà de trouver comment contourner sa rétention."
    $ j15_trial_plan("medium", "elen")
    elen inquiet "Moi, je voudrais retrouver une dame que j'ai vue dans un reportage sur les campements. Elle avait un petit garçon qui portait une veste beaucoup trop grande. J'ai cherché dans les rapports, j'ai trouvé plein de chiffres, mais je sais même pas si elle est arrivée quelque part."
    ryn fatigue "Tu pourras pas la retrouver avec juste ça."
    elen triste "Je sais bien ! Mais si j'ai d'autres informations, je peux peut-être essayer."
    iris reflexion "Et si cette dame n'a pas envie d'être retrouvée ?"
    elen surpris "Ah ?"
    $ j15_trial_plan("close", "iris")
    iris raison "Je veux dire, par toi ou par n'importe qui d'autre. Tu ne sais pas de quoi elle essaie de s'éloigner."
    elen inquiet "Je voulais juste savoir si elle allait bien."
    iris neutre "Je sais. C'est pas contre toi."
    julian determine "Et on pourra enfin vérifier ce qu'on nous a raconté. Elen, tu te souviens du nom de la chaîne, au moins ?"
    elen reflexion "Non... Attends, pourquoi ?"
    nyra raison "Julian. Laisse-la chercher plus tard."
    nyra raison "Je vais te poser une question, Julian. Est-ce que tu as lu la formulation jusqu'au dernier mot ?"
    julian reflexion "Je n'en ai pas trouvé de particulièrement mystérieux."
    nyra raison "Alors lis-la."
    show screen j15_archive_document("texte")
    julian agace "« Rendre consultables par tous les citoyens toutes les informations détenues par ARCHIVE. » Voilà. J'espère que l'interprétation était suffisamment captivante."
    hide screen j15_archive_document
    $ j15_trial_plan("close", "lysa")
    lysa reflexion "Toutes."
    tomas raison "Oui. C'est ce qui est écrit."
    mara raison "Quoi, toutes ? Même ce qu'ils gardent sur nous ?"
    $ j15_trial_reactions([("elen","surpris"),("tomas","inquiet"),("iris","reflexion")])
    call reactions([("elen","surpris"),("tomas","inquiet"),("iris","reflexion")]) from _call_j15_archive_scope_reactions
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
    $ j15_trial_view("close", "iris", "reflexion")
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
    $ j15_trial_plan("low", "julian")
    julian agace "Je défends le principe ! Kami sait déjà tout ce qu'il y a dans ARCHIVE. C'est elle qui juge et sanctionne. Si nous avons le droit de regarder ses fichiers, son monopole sur l'information disparaît. Ses sanctions, elles, ne changent pas."
    tomas raison "C'est exact sur les sanctions."
    sael raison "Et ça pourrait permettre de prouver qu'un rapport a été falsifié, si les éléments qui le contredisent sont accessibles."
    noam reflexion "Mais ce que quelqu'un fait d'une information, c'est pas nécessairement une sanction de Kami."
    ryn raison "Ça dépend de ce qu'il trouve."
    noam reflexion "Quoi ?"
    $ j15_trial_plan("medium_r", "ryn")
    ryn agace "Bah regarde hier. Si on avait pu lire ton dossier, on aurait peut-être compris ce qui t'arrivait avant que tout le monde se foute sur la gueule."
    $ j15_trial_plan("close", "noam")
    noam surpris "Tu veux dire mon dossier personnel ?"
    ryn raison "Oui. Tes antécédents, les trucs que Kami a enregistrés. Enfin, ce qu'il y a dedans, j'en sais rien."
    iris colere "Ryn !"
    ryn colere "Quoi ?! J'essaye de donner un exemple !"
    sael reflexion "Il est vrai qu'on aurait peut-être pu vérifier certaines choses avant de lui poser des questions."
    noam colere "Attends, Sael. T'aurais vraiment fait ça ?"
    sael inquiet "J'ai dit « peut-être ». Je ne sais pas ce qu'il y aurait eu à vérifier."
    mara agace "Mais pourquoi vous reparlez encore du sel ?!"
    ryn colere "Parce que je peux enfin expliquer pourquoi j'aurais préféré avoir des informations plutôt que de me prendre un coup !"
    $ j15_trial_reactions([("iris","colere"),("noam","inquiet"),("sael","inquiet")])
    call reactions([("iris","colere"),("noam","inquiet"),("sael","inquiet")]) from _call_j15_archive_personal_reactions
    $ j15_trial_plan("medium", "julian")
    julian determine "Vous voyez ? Hier encore on a passé des heures à essayer de comprendre. Si on avait eu accès à quelque chose de concret..."
    noam colere "Non, attends."
    $ j15_trial_plan("close", "julian")
    julian agace "Je termine ! Kami possédait déjà ces informations hier, Noam. Ses sanctions ne changent pas. Personne n'obtiendra de nouveau moyen de pression sur les autres."
    pause .35
    $ j15_trial_view("dutch", "noam", "reflexion")
    think "Il vient de dire que rien ne changeait entre nous. Pourtant, Ryn nous explique précisément ce qu'il aurait fait avec une information qu'il ne pouvait pas obtenir."
    $ j15_trial_reactions([("ryn","raison"),("noam","colere"),("julian","determine")])
    call reactions([("ryn","raison"),("noam","colere"),("julian","determine")]) from _call_j15_archive_objection_looks
    think "Il faut que je l'arrête. Maintenant."
    stop music fadeout .25
    $ j15_trial_close()
    # Durée estimée : 4 à 5 minutes (hors pauses joueur).
    jump j15_vote_archive_refutation


label j15_vote_archive_refutation:
    $ trial_end()
    $ kd_polish_reset()
    $ release_cam(t=0.0)
    $ kd_music_cue(kd_ost("music_refutation", "music_politics"), fadein=.35, fadeout=.4)
    call refutation_run("j15_archive_privacy") from _call_j15_archive_refutation
    $ j15_vote_refuted = isinstance(_return, (tuple, list)) and _return[0] == "success"
    if not j15_vote_refuted:
        $ kd_polish_reset()
        $ release_cam(t=0.0)
        scene bg_conclave at adaptive_fullscreen
        $ j15_trial_open(resume=True, establish=False)
        $ j15_trial_plan("medium", "nyra")
        nyra raison "Noam. Ne confonds pas le droit de consulter les décisions de Kami avec l'accès au dossier de ton voisin. C'est cette distinction qu'il faut établir."
        $ j15_trial_close()
        menu:
            "Reprendre la réfutation":
                jump j15_vote_archive_refutation
            "Répondre sans chronomètre":
                jump j15_vote_archive_accessible
            "Laisser les autres intervenir":
                jump j15_vote_archive_response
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
    $ trial_end()
    $ kd_polish_reset()
    $ release_cam(t=0.0)
    scene bg_conclave at adaptive_fullscreen
    $ j15_trial_open(resume=True, establish=False)
    if j15_vote_refuted:
        $ j15_trial_view("close", "noam", "determine")
        call play_noam_interupt from _call_j15_archive_noam_objection
    else:
        $ j15_trial_plan("medium", "iris")
        iris raison "Attends, Julian. Si Ryn a accès au dossier de Noam et qu'il décide de s'en servir contre lui, c'est bien un moyen de pression de plus. Tu viens d'entendre ce qu'il nous a dit."
        noam hesitation "C'est ce que j'essayais de dire."
    $ kd_music_cue(kd_ost("music_politics", "music_politics"), fadein=.35, fadeout=.4)
    if j15_vote_refuted:
        $ j15_trial_plan("impact", "noam")
        noam determine "Attends, Julian ! Tu viens de dire que personne n'obtiendra de nouveau moyen de pression. Mais Ryn vient de dire ce qu'il aurait fait de mon dossier s'il avait pu le lire !"
        $ award_stat_xp("logique", 1)
    julian reflexion "Il aurait peut-être compris ce qui t'arrivait."
    noam colere "Il y avait pas besoin de mon dossier pour comprendre que j'avais envie qu'il me lâche !"
    $ j15_trial_plan("medium_l", "ryn")
    ryn agace "J'ai cru qu'il t'était arrivé quelque chose, Noam. Quand tu refuses de nous répondre et que t'essaies de partir, qu'est-ce que tu veux que je pense ?"
    noam colere "Que j'ai envie que tu me laisses tranquille. T'as besoin de mon dossier pour comprendre ça ?"
    noam colere "Et si t'avais trouvé un truc qui te paraissait suspect, t'aurais fait quoi ? Tu m'aurais laissé sortir ?"
    $ j15_trial_plan("close", "ryn")
    ryn hesitation "Bah... ça dépend de ce que je trouve !"
    stop music fadeout .25
    pause .3
    call cutin("noam", _("ÇA DÉPEND ?"), expr="colere") from _call_j15_archive_noam_cutin
    $ j15_trial_plan("close", "noam")
    noam colere "Mais c'est MON dossier ! Et c'est toi qui vas décider, en le lisant, si j'ai le droit de m'en aller ?!"
    ryn colere "T'es en train de me faire dire n'importe quoi !"
    iris colere "C'est toi qui viens de lui répondre, Ryn !"
    sael colere "Attendez. On a vraiment l'intention de remettre tout ce qui s'est passé hier sur la table ?"
    noam colere "Oui ! Parce que vous êtes en train de demander le droit de le faire à n'importe qui !"
    mara colere "Noam, arrête de gueuler ! Je t'entends depuis tout à l'heure !"
    noam agace "Bah écoute ce que je dis, alors !"
    mara colere "JE T'ÉCOUTE !"
    $ j15_trial_reactions([("elen","inquiet"),("elias","surpris"),("tomas","inquiet")])
    call reactions([("elen","inquiet"),("elias","surpris"),("tomas","inquiet")]) from _call_j15_archive_breakdown
    $ j15_trial_view("room")
    "Pendant quelques secondes, plus personne ne s'écoute. Elias essaie de dire quelque chose ; Julian parle par-dessus lui. Ryn et Mara s'engueulent sur ce que je viens de dire."
    $ j15_trial_plan("impact", "nyra")
    nyra colere "ASSEZ !"
    $ j15_trial_plan("medium", "nyra")
    pause .45
    nyra raison "Ryn. Ce que tu aurais fait hier, tu ne le sais pas. Noam n'a pas à te montrer son dossier. Ce n'est pas négociable ici."
    ryn agace "J'ai compris."
    noam colere "Non, t'as pas compris !"
    iris raison "Noam. Laisse. Il a entendu."
    lysa raison "Et Julian, t'as toujours pas répondu à sa question."
    $ kd_music_cue(kd_ost("music_politics", "music_politics"), fadein=1.0, fadeout=.4)
    julian fatigue "D'accord. J'ai dit une connerie. Noam, je retire ce que j'ai dit sur ton dossier."
    julian determine "Mais les autres rapports ? J'y ai pensé bien avant de venir ici. On n'aura peut-être jamais une autre occasion de les obtenir."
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
    $ j15_trial_plan("close", "iris")
    iris raison "Je peux t'en donner, des exemples. Des enfants dont les parents ne vivent plus ensemble, et à qui on demande de ne pas donner leur adresse à quelqu'un. Tu rends l'adresse accessible, et tu viens d'annuler tout ce qu'on fait pour les protéger."
    ryn fatigue "C'est pas ce que je veux, Iris."
    iris raison "Je sais. Ce que je veux savoir, c'est si le texte l'empêche."
    julian reflexion "Nous ne savons pas si ARCHIVE conserve ce type de renseignement."
    iris agace "Alors demande-lui !"
    tomas raison "Elle peut au moins nous dire s'il y a une exception pour les dossiers individuels."
    nyra raison "D'accord. Je lui transmets la question."
    julian fatigue "Très bien. Mais s'il vous plaît, une réponse. Pas un nouveau discours sur la définition de l'information."
    $ j15_trial_plan("medium", "iris")
    iris raison "Kami, est-ce que les informations personnelles sur les enfants et leurs familles seraient consultables par n'importe qui ? Même sans leur accord ?"
    play sound sfx_announce
    if not kd_trial_live():
        $ j15_trial_close()
        show screen kami_broadcast_ui
    if not kd_trial_live():
        scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    $ trial_kami("professeur")
    kami "L'amendement ne contient aucune exception pour les informations médicales ou celles des mineurs détenues par ARCHIVE."
    if not kd_trial_live():
        scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    $ trial_kami("taquin")
    kami "Vous aviez pourtant toute la journée pour choisir vos mots. Je vous laisse admirer le résultat."
    if not kd_trial_live():
        hide screen kami_broadcast_ui
        scene bg_conclave at adaptive_fullscreen
        $ j15_trial_open(resume=True)
    $ j15_trial_view("close", "iris", "inquiet")
    $ j15_trial_reactions([("iris","inquiet"),("elen","triste"),("julian","inquiet")])
    call reactions([("iris","inquiet"),("elen","triste"),("julian","inquiet")]) from _call_j15_archive_privacy_reactions
    iris inquiet "Alors on change le texte. On ouvre les rapports sur tes décisions, pas les dossiers des gens."
    nyra raison "Je vérifie."
    show screen j15_archive_document("verrou")
    pause .65
    hide screen j15_archive_document
    $ j15_trial_plan("close", "nyra")
    nyra fatigue "Non. La formulation est verrouillée depuis le premier jour."
    iris colere "Même pas retirer une partie ? On est onze ici, on pourrait se mettre d'accord."
    if not kd_trial_live():
        $ j15_trial_close()
        show screen kami_broadcast_ui
    if not kd_trial_live():
        scene bg_diffusion_einstein at adaptive_fullscreen with dissolve
    $ trial_kami("einstein")
    kami "Vous votez sur le texte tiré au sort. Vous ne pouvez pas réécrire aujourd'hui les propositions déposées le premier jour."
    if not kd_trial_live():
        scene bg_diffusion_zen at adaptive_fullscreen with dissolve
    $ trial_kami("zen")
    kami "Quelle chance que je ne sois pas responsable de sa rédaction !"
    if not kd_trial_live():
        hide screen kami_broadcast_ui
        scene bg_conclave at adaptive_fullscreen
        $ j15_trial_open(resume=True)
    pause .55
    iris colere "C'est complètement con."
    elen surpris "Iris..."
    iris agace "Non, mais on pourrait tous être d'accord ! Il suffirait de changer trois mots ! On est onze à en parler, ça fait quoi si on les change ?"
    tomas fatigue "Ce n'est pas prévu. Les propositions ont été déposées le premier jour."
    iris colere "Je viens de l'entendre, Tomas !"
    julian fatigue "Alors il va falloir prendre une décision sur celle-ci."
    mara raison "Bon. Et toi, t'es prêt à ce qu'on lise les dossiers des gamins ?"
    julian agace "Non ! Et j'aimerais que tu arrêtes de me poser la question comme si j'allais personnellement les distribuer dans la rue."
    mara raison "Mais tu vas voter pour."
    $ j15_trial_plan("close", "julian")
    julian fatigue "Oui. Ça ne me plaît pas, Mara. Mais si quelqu'un me donne une autre façon d'obtenir le rapport de la personne qui a disparu, je prends. Je veux pas sortir d'ici avec les mêmes trois lignes qu'avant."
    sael reflexion "Il est possible que ce soit la seule chance que nous ayons d'obtenir certains rapports."
    ryn raison "Et les gens dont vous parlez auront peut-être aussi accès à des choses qui peuvent les aider."
    iris fatigue "Peut-être."
    lysa reflexion "J'aimerais bien savoir un truc. Si on ouvre ARCHIVE, est-ce que quelqu'un peut encore choisir de pas lire les dossiers ?"
    tomas raison "Bien sûr. Le texte ne rend pas la consultation obligatoire."
    lysa blase "Non, je veux dire : est-ce que je peux empêcher les autres de me raconter ce qu'ils ont lu ?"
    elias reflexion "Ah."
    $ j15_trial_plan("medium_l", "lysa")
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
    $ j15_trial_plan("close", "iris")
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
    $ j15_trial_plan("medium", "nyra")
    nyra raison "Une minute. Puis on vote. Aucun de vous n'a à annoncer ce qu'il fera de son bulletin."
    $ j15_trial_view("close", "iris", "fatigue")
    pause .65
    think "Je regarde Iris. Elle ne me regarde pas. Je pourrais encore lui demander ce qu'elle compte faire. Je n'en ai pas envie."
    $ j15_trial_view("medium", "noam", "hesitation")
    think "Il n'y a pas de bonne réponse qui n'ait aucun prix. Et il va falloir appuyer sur un bouton."
    $ j15_trial_close()
    # Durée estimée : 4 à 5 minutes (hors interactions).
    jump j15_vote_archive_ballot


label j15_vote_archive_ballot:
    $ j15_trial_close()
    $ kd_polish_reset()
    $ release_cam(t=0.0)
    $ vote_phase3_amendment_override = DOSSIER_PROPOSITIONS["p5_vote_archive"]["formulation"]
    $ vote_phase3_time_left = 20
    $ vote_phase3_hover_side = None
    $ vote_phase3_player_choice = None
    $ kd_ending_checkpoint("j15_archive_ballot")
    $ renpy.block_rollback()
    stop music fadeout .6
    scene black with dissolve
    $ _j15_ballot = renpy.call_screen("vote_screen", duration=20, archive_vote=True)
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
    $ j3_vote_first_against_hold = False
    $ kd_music_cue(kd_ost("music_refutation", "music_politics"), fadein=1.0, fadeout=.6)
    $ renpy.call_screen("vote_phase3_tally_screen")
    $ j15_archives_open = False
    $ amendement_passe = False
    $ vote_phase3_amendment_override = None
    $ roadmap_complete("j15_archive_debate")
    $ roadmap_set_current("j15_archive_rejected")
    stop music fadeout .5
    play sound sfx_announce
    scene bg_conclave at adaptive_fullscreen
    $ j15_trial_open(resume=True, establish=False)
    if not kd_trial_live():
        $ j15_trial_close()
        show screen kami_broadcast_ui
    if not kd_trial_live():
        scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    $ trial_kami("taquin")
    kami "Et voilà ! Au moins un vote défavorable. L'amendement est rejeté. Les droits d'accès à ARCHIVE demeurent inchangés."
    if not kd_trial_live():
        scene bg_diffusion_zen at adaptive_fullscreen with dissolve
    $ trial_kami("zen")
    kami "Vous pouvez avoir presque tout le monde de votre côté et rentrer les mains vides. Merci pour votre participation."
    kami "Vous pouvez disposer."
    if not kd_trial_live():
        hide screen kami_broadcast_ui
        scene bg_conclave at adaptive_fullscreen
        $ j15_trial_open(resume=True)
    $ j15_trial_view("close", "noam", "fatigue")
    pause .75
    if j15_vote_choice == "contre":
        think "J'ai appuyé contre. Je savais que ça pouvait arriver. Je ne m'attendais pas à avoir autant de mal à regarder Julian."
    elif j15_vote_choice == "pour":
        think "Mon bulletin n'a rien changé. Je regarde le terminal éteint et j'essaie de ne pas revenir sur ce que j'ai choisi."
    else:
        think "Je n'ai pas bloqué le texte. Pourtant je n'arrive pas à me sentir extérieur à ce résultat."
    $ j15_trial_plan("close", "julian")
    julian decu "On y était presque. Je sais même pas quand on aura une autre occasion pareille."
    ryn colere "Bon, qui a voté contre ? On a passé une heure à discuter, j'aimerais au moins savoir qui nous a bloqués."
    $ j15_trial_plan("medium", "nyra")
    nyra raison "Non. Les bulletins sont secrets. Si quelqu'un veut expliquer son vote, il le fera de lui-même. Je ne veux pas d'interrogatoire."
    tomas fatigue "On peut être déçus sans recommencer ce qui s'est passé après le dernier scrutin. Rentrez, on en reparlera quand on sera moins énervés."
    $ j15_trial_plan("close", "ryn")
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
    $ j15_trial_leave("ryn")
    $ j15_trial_view("trio", "tomas", "fatigue")
    "Ryn sort sans nous répondre. Les autres commencent à ranger leurs affaires."
    $ j15_trial_view("close", "julian", "decu")
    pause .65
    "Julian reste devant son terminal éteint. Il ne bouge même pas lorsque je passe à côté de lui."
    $ j15_trial_close()
    $ kd_polish_reset()
    call MAYBE_PLAY_SCRIPTED_DOOR("couloir", "couloir_dortoir") from _call_j15_archive_conclave_exit
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    "Je préfère ne pas traîner dans la salle. Je consulte l'heure, puis range ma tablette sans ouvrir la conversation avec Kael."
    "Je ne sais pas ce qu'il a trouvé. Après le débat, je n'ai plus envie de lui courir après pour lui demander des comptes."
    "Iris me rejoint dans le couloir."
    $ showGroup([("iris", "fatigue", .30), ("noam", "reflexion", .70)], instant=True)
    iris fatigue "Noam. T'as un moment ce soir ? J'aimerais qu'on parle, mais pas ici."
    noam neutre "Ouais. Dans ma chambre ?"
    iris neutre "D'accord. Je vais d'abord passer dans ma chambre. Je te rejoins tout à l'heure."
    $ hideGroup()
    $ kd_polish_reset()
    call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre") from _call_j15_archive_room_door
    scene bg_chambre at adaptive_fullscreen with fade
    "Je pose la tablette sur le bureau. J'ouvre la conversation de Kael, puis je la referme avant d'avoir écrit quoi que ce soit."
    "Je n'ai pas faim. Je m'allonge tout habillé, avec encore la voix de Ryn dans la tête."
    # Durée estimée : 1 à 2 minutes, dépouillement compris.
    jump j15_vote_archive_evening

label j15_vote_archive_evening:
    $ trial_end()
    $ kd_direct.end(restore=False)
    $ release_cam(t=0.0)
    $ current_period = "Soir"
    scene bg_chambre at adaptive_fullscreen with fade
    play music audio.music_friendship_02 fadein 1.5 fadeout .6
    "Quelqu'un frappe à la porte. Je reconnais Iris avant même d'avoir fini de l'ouvrir."
    $ showGroup([("iris", "fatigue", .36), ("noam", "neutre", .64)], instant=True)
    $ kd_direct.begin("casual", auto=False)
    $ kd_direct.shot("wide", hold=0)
    iris fatigue "Je peux entrer ? J'ai pas envie que Ryn me tombe dessus."
    noam neutre "Bien sûr. Assieds-toi."
    "Elle s'installe sur le bord du lit. Avant de parler, elle lève les yeux vers le cache devant la caméra."
    $ kd_direct.shot("two", ("iris", "noam"), hold=3)
    iris neutre "Ça enregistre encore le son, hein ?"
    noam neutre "Ouais. Si tu veux, on parle doucement."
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
            noam neutre "Tu peux pas refaire le vote toute seule dans ta tête, Iris. On était onze."
            iris hesitation "Ouais. Je sais. Merci."
        "Lui dire que le rejet a aussi un prix.":
            noam fatigue "Je comprends ton vote. Mais je pense aussi aux gens de Limen. On peut pas faire comme si le résultat n'avait aucune conséquence."
            iris raison "Je sais. C'est précisément pour ça que je voulais t'en parler."
            iris fatigue "J'avais même commencé un message pour demander un rapport. J'ai tout effacé. Je me sens pas mieux pour autant."
            noam neutre "Tu as le droit de regretter une conséquence sans regretter ton choix."
        "Partager ses doutes.":
            noam fatigue "J'arrive pas à décider lequel des deux me paraît le pire. Tout savoir ou rester comme ça."
            iris neutre "Ouais. Au moins, on est deux."
            noam fatigue "J'aurais préféré qu'on vote sur deux textes. Là, j'arrive même pas à expliquer mon propre choix sans me contredire."
            iris sourire "Tu veux qu'on rédige le prochain ensemble ? Avec un dictionnaire et un marteau pour ceux qui veulent rajouter un mot."
    "Elle se frotte les yeux puis regarde les provisions sur mon bureau."
    iris surpris "Eh ben. T'as dévalisé la cafétéria ?"
    noam neutre "Non, quelqu'un a laissé ça devant ma porte ce matin. Je sais même pas qui."
    iris reflexion "Un sac entier ?"
    noam neutre "Ouais. Avec un mot pour me dire de rester tranquille."
    iris fatigue "Au moins quelqu'un a eu une façon moins débile de s'inquiéter pour toi."
    menu:
        "Partager les provisions avec Iris.":
            $ j15_vote_shared_provisions = True
            "Je prends deux paquets et lui en tends un."
            noam neutre "Tiens. On peut manger ici si t'as pas envie de retourner là-bas."
            iris neutre "T'es sûr ?"
            noam neutre "Il y en a encore. Prends."
            "Elle finit par accepter. Elle retourne son paquet et commence à lire les ingrédients à voix haute."
            iris reflexion "Attends, tu comprends ce que c'est, ça ?"
            noam sourire "Pas la moindre idée. Mais ça se mange."
            iris sourire "Quelle confiance. On dirait Elen."
            "On finit chacun notre paquet."
        "Garder les provisions pour plus tard.":
            "Je referme le sac. J'ai encore ce drôle de sentiment de ne pas savoir d'où vient tout ça."
            noam neutre "Je vais garder le reste pour demain. Désolé."
            iris neutre "Pas de souci. Je passerai prendre quelque chose en repartant."
    iris reflexion "Au fait, regarde. J’avais commencé à préparer un exercice pour les enfants avant de venir ici. Un petit débat. Si je leur propose d’ouvrir toutes les archives, tu crois qu’ils vont trouver le même problème que nous ?"
    noam neutre "Si tu leur dis qu’ils pourront lire les secrets de leurs copains, je pense qu’ils vont voter pour avant que tu termines ta phrase."
    iris sourire "C’est bien pour ça que je veux leur faire défendre l’autre avis après. Ils sont très forts pour se donner raison. Beaucoup moins pour essayer de comprendre celui qu’ils viennent d’engueuler."
    noam sourire "Tu veux venir leur donner des cours au Conclave ?"
    iris sourire "Non merci. J’ai déjà assez de boulot avec les vrais enfants."
    "Elle me montre quelques exemples sur sa tablette."
    iris sourire "Regarde celui-là. Les enfants doivent défendre une idée pendant cinq minutes, puis l'inverse."
    noam taquin "Fais-les commencer avec un sujet facile. Genre, qui doit débarrasser la table."
    iris rire "Tu serais surpris. J'ai déjà essayé avec les places près de la fenêtre. J'ai cru qu'on allait finir par devoir organiser des élections."
    iris fatigue "Tu sais ce qui me manque le plus ? Pouvoir rentrer chez moi sans avoir quelqu'un qui me demande ce que je compte faire le lendemain."
    noam neutre "Moi, c'est Juliette qui me manque. Elle me demanderait la même chose, mais au moins ça me ferait plaisir."
    iris sourire "Tu vas avoir trente jours de retard dans ses histoires. Prépare-toi."
    noam sourire "À mon avis, elle a déjà prévu de me raconter chaque journée."
    "Je ris. Ça me fait bizarre de pouvoir finir une conversation sans avoir besoin de me défendre."
    iris neutre "Merci d'être venu au vote, au fait. Même si c'est pas la journée qu'on aurait voulue."
    noam neutre "Merci d'être venue me voir."
    "Elle se lève et remet sa veste en place."
    iris neutre "Allez. Dors un peu. On se voit demain."
    $ kd_direct.end(restore=False)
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
    "Le sac est toujours sur mon bureau. Je récupère le mot, le glisse dessous et replie le sac."
    pause .55
    "J'éteins la lumière."


    scene black with dissolve
    $ j15_vote_completed = True
    $ roadmap_complete("j15_archive_rejected")
    $ roadmap_complete("day_15_0_1_1_0")
    # Ne pas converger vers J16 de L'Origine : ce jour suppose l'ouverture d'ARCHIVE.
    $ devoures_provisions = 4 if j15_vote_shared_provisions else 6
    $ devoures_choice = "refuser"
    $ devoures_policy = "collectif"
    call end_day("16", sleeping=True) from _call_end_day_devoures_j15
    # Durée estimée : 2 à 3 minutes, selon choix de dialogue.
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

# Insert documentaire : aucune donnée nouvelle, uniquement ce que le débat établit.
transform j15_archive_insert_in:
    alpha 0.0
    yoffset 12
    easeout .16 alpha 1.0 yoffset 0

screen j15_archive_document(kind):
    zorder 80
    # Plan de coupe entièrement opaque, jusque sous le HUD de dialogue.
    $ doc_height = config.screen_height - (KDTS_DIALOGUE_HEIGHT if kd_trial_say_active() else gui.textbox_height)
    fixed:
        xysize (1920, doc_height)
        add Solid("#07111f")
        add Solid("#152638", xysize=(1920, 2)) ypos (doc_height-2)
        fixed at j15_archive_insert_in:
            xpos 250
            ypos 122
            xysize (1420, 540)
            add Solid("#101f30", xysize=(1420,540))
            add Solid("#3b627b", xysize=(1420,2))
            add Solid("#5cd3ff", xysize=(5,540))
            add Solid("#192e40", xysize=(1408,84)) xpos 6 ypos 4
            add Solid("#30485d", xysize=(1308,1)) xpos 56 ypos 130
            add Solid("#30485d", xysize=(1308,1)) xpos 56 ypos 424
            vbox:
                xpos 56
                ypos 26
                xsize 1308
                spacing 36
                if kind == "rapport":
                    text _("ARCHIVE / RAPPORT DE DISTRIBUTION") font "fonts/Rajdhani-SemiBold.ttf" size 34 color "#9cd9f1"
                    text _("Rapport : district Harmonie") size 31 color "#c3d6e4"
                    text _("Annexe — tableau de répartition") size 42 color "#edf4fa"
                    null height 8
                    frame:
                        background Solid("#331d2b")
                        padding (24, 16)
                        xfill True
                        text _("ANNEXE — ACCÈS REFUSÉ") size 31 color "#ff9aa1"
                else:
                    text _("ARCHIVE / AMENDEMENT") font "fonts/Rajdhani-SemiBold.ttf" size 34 color "#9cd9f1"
                    null height 12
                    text _("Rendre consultables par tous les citoyens {color=#84D8FA}toutes les informations{/color} détenues par ARCHIVE.") size 45 color "#edf4fa" xmaximum 1220
                    if kind == "verrou":
                        frame:
                            background Solid("#331d2b")
                            padding (24,16)
                            xfill True
                            text _("DÉPÔT CLÔTURÉ — MODIFICATION INDISPONIBLE") size 29 color "#ff9aa1"
            add Solid("#5cd3ff", xysize=(90,3)) xpos 56 ypos 485
            text "05" font "fonts/Rajdhani-SemiBold.ttf" size 31 color "#7895ab" xpos 1290 ypos 470
