# J15 — Le prix de la transparence.
# Branche gratuite : refus de l'ouverture d'ARCHIVE. J16 reste à écrire.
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
            ("julian", "determine", _("Si on ouvre ARCHIVE, tout le monde pourra enfin vérifier les décisions de Kami.")),
            ("tomas", "raison", _("On pourra comparer les rapports avec ce que les districts ont réellement vécu.")),
            ("julian", "raison", _("On ne change pas les sanctions. Et puisque Kami possède déjà ces données, [[personne n'obtiendra de nouveau moyen de pression sur les autres]].")),
            ("ryn", "agace", _("Si on avait pu lire le dossier de Noam hier, on aurait peut-être compris ce qui lui arrive.")),
            ("nyra", "raison", _("Le texte porte sur toutes les informations détenues par ARCHIVE, pas uniquement sur les actes de Kami.")),
        ],
        fragments=[
            ("p5_transparence", _("Transparence publique")),
            ("p5_donnees_privees", _("Toutes les informations — données privées")),
            ("p5_validation", _("Commandement V")),
            ("p5_index_complet", _("Synchronisation des index")),
        ],
        solution={(2, 0): "p5_donnees_privees"},
        miss={
            "default": _("Il faut montrer ce que les citoyens pourraient apprendre les uns sur les autres, pas seulement sur Kami."),
        },
        lives=3, line_time=7.0,
    )

label j15_vote_archive_begin:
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
    $ showGroup([("noam", "fatigue", .22), ("iris", "inquiet", .48), ("nyra", "raison", .76)])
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
    $ showGroup([("iris", "neutre", .33), ("noam", "fatigue", .71)])
    iris "Tu viens ?"
    noam "Ouais. Je sais même pas encore pour quoi je vais voter."
    iris raison "C'est pas grave. Moi non plus, j'ai pas envie de décider avant d'avoir entendu tout le monde."
    "Elle attend que je range ma tablette avant de repartir."
    $ hideGroup()
    scene bg_conclave at adaptive_fullscreen with dissolve
    play music audio.music_politics fadein 1.0 fadeout .6
    "La salle est presque pleine. Je repère immédiatement le siège vide de Kael. Elias regarde sa tablette, puis le siège à côté de lui, avant de la ranger."
    $ showGroup([("ryn", "agace", .18), ("elias", "fatigue", .43), ("tomas", "raison", .68), ("nyra", "raison", .88)])
    ryn colere "Il est vraiment pas venu. Sérieusement, Elias, vous êtes incapables de vous organiser tous les deux pour qu'il soit là une heure ?"
    elias fatigue "Je suis pas son père. Il avait un truc à faire et il m'a rien demandé."
    tomas raison "On va arrêter de faire le procès de quelqu'un qui n'est pas là pour répondre. Il sait que son absence compte comme une abstention."
    nyra raison "On est onze. Ça suffit pour délibérer et voter. Asseyez-vous."
    $ hideGroup()
    play sound sfx_announce
    show screen kami_broadcast_ui
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    kami "Bonjour à mes onze représentants présents ! Le douzième a apparemment trouvé une occupation plus intéressante."
    kami "Cinquième scrutin. Rendre consultables par tous les citoyens toutes les informations détenues par ARCHIVE."
    kami "Le Commandement V impose actuellement la validation d'ARCHIVE pour toute information diffusée. Vous connaissez le règlement : au moins un suffrage favorable et aucun suffrage défavorable."
    kami "Je vous laisse en débattre. Ce serait dommage de voter sans même avoir imaginé ce que les autres pourraient apprendre sur vous."
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("julian", "determine", .16), ("tomas", "raison", .40), ("elen", "inquiet", .65), ("lysa", "blase", .86)])
    julian determine "Pour moi c'est le premier texte depuis qu'on est arrivés qui nous permet de contrôler réellement ce qu'elle fait. On a discuté du commerce, des frontières, des rassemblements. À chaque fois, on devait se contenter des chiffres que Kami acceptait de nous montrer. Vous voyez bien qu'on ne peut pas continuer comme ça."
    tomas raison "Il y a des comptes rendus dont je connais l'existence sans pouvoir les consulter. Si les citoyens obtiennent les documents d'origine, ils pourront confronter les décisions aux témoignages. On ne sera plus obligés de débattre à partir de trois tableaux incomplets."
    elen inquiet "Alors on pourrait savoir ce qui est arrivé aux gens des campements ? Même à ceux dont on n'a jamais eu de nouvelles ?"
    tomas raison "Si ARCHIVE conserve les rapports, oui. Mais il faudra aussi apprendre à les lire."
    lysa blase "Et à vérifier ce qu'il y a dedans. Si un rapport est faux, le fait que tout le monde puisse le lire va pas le rendre vrai."
    julian raison "Au moins, quelqu'un d'autre pourra le contester. Aujourd'hui on n'a même pas cette possibilité."
    $ hideGroup()
    $ showGroup([("ryn", "colere", .16), ("sael", "raison", .39), ("mara", "neutre", .64), ("elias", "reflechit", .86)])
    ryn colere "J'ai des noms de Gardiens dont on m'a jamais expliqué la mort. On nous a juste dit qu'ils avaient enfreint une règle ou qu'ils avaient disparu de leur secteur. Si je peux enfin lire leurs dossiers, je vois pas ce que j'ai à hésiter."
    sael raison "Il y a aussi les décisions prises à la frontière. Les familles ont le droit de savoir ce qui est arrivé aux leurs."
    mara "D'accord. Mais on parle des rapports sur les morts, ou aussi de tout ce qu'ARCHIVE garde sur les vivants ? Parce que c'est pas la même chose."
    elias reflechit "On a déjà du mal à vérifier une panne dans cette station. Moi, si on me donne les données complètes, je prends. Mais j'ai pas besoin de savoir ce que Mara a raconté à son médecin."
    $ hideGroup()
    $ showGroup([("nyra", "raison", .18), ("julian", "raison", .40), ("noam", "reflexion", .64), ("iris", "inquiet", .86)])
    nyra raison "C'est précisément ce qui me pose problème. Le texte ne prévoit aucune exception. Je veux les rapports autant que vous, mais relisez la phrase. Il n'est pas écrit que seules les décisions de Kami deviennent consultables."
    julian raison "On ne change ni les sanctions ni les pouvoirs de Kami. Elle possède déjà ces informations. Personne n'obtiendra de nouveau moyen de pression sur les autres, on aura juste accès à ce qu'elle sait."
    $ hideGroup()
    $ showGroup([("ryn", "agace", .20), ("sael", "raison", .46), ("noam", "inquiet", .76)])
    ryn agace "Ça nous aurait bien aidés hier. Si on avait pu lire ton dossier, Noam, on aurait peut-être compris ce qui t'arrive au lieu de demander à tout le monde."
    sael raison "Des antécédents auraient permis d'écarter certaines hypothèses. Je n'aurais pas eu à partir de rien."
    "Je regarde Sael. J'ai encore en tête la main de Ryn sur ma mâchoire. Elle parle de mon dossier comme si j'étais pas dans la pièce."
    think "Julian dit qu'on ne donnerait aucun pouvoir nouveau aux gens. Pourtant Ryn vient de dire exactement ce qu'il ferait de ces informations."
    $ hideGroup()
    jump j15_vote_archive_refutation

label j15_vote_archive_refutation:
    call refutation_run("j15_archive_privacy") from _call_j15_archive_refutation
    $ j15_vote_refuted = isinstance(_return, (tuple, list)) and _return[0] == "success"
    if not j15_vote_refuted:
        scene bg_conclave at adaptive_fullscreen
        $ showGroup([("noam", "reflexion", .30), ("nyra", "raison", .70)])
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
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("noam", "determine", .18), ("julian", "reflexion", .43), ("nyra", "raison", .68), ("iris", "inquiet", .88)])
    call play_noam_interupt
    noam determine "Non. Tu viens de dire qu'on ne donnerait à personne de nouveau moyen de pression. Le texte dit toutes les informations, Julian. Si ça passe, Ryn pourra lire mon dossier alors qu'hier il en était incapable. Lui, il y gagne quelque chose. Moi, je perds le droit de choisir ce que je lui raconte."
    julian raison "Attends, je ne dis pas que c'est souhaitable. Je dis qu'on a une occasion de rendre publiques les décisions de Kami."
    noam colere "Mais c'est pas uniquement ça qu'on vote ! Nyra nous l'a dit hier. On ne sait même pas ce qu'il y a dans ces dossiers et tu nous demandes de les mettre à disposition de tout le monde."
    $ hideGroup()
    $ showGroup([("noam", "colere", .17), ("sael", "raison", .42), ("ryn", "agace", .65), ("iris", "inquiet", .87)])
    noam colere "Sael, si t'avais lu un truc suspect sur moi hier, tu m'aurais laissé sortir de ta chambre quand je te l'ai demandé ? Ou ça t'aurait donné une raison de plus de me retenir ?"
    sael raison "Je voulais savoir si tu faisais une crise. Je n'avais pas l'intention de te blesser. Avec des renseignements fiables, j'aurais peut-être procédé autrement."
    noam colere "Mais c'était à moi de décider si je voulais te parler de ma santé ! Je t'ai dit non. Plusieurs fois. Tu t'es arrêtée seulement quand Ryn m'a lâché."
    ryn colere "Tu veux qu'on recommence toute cette histoire ? On essayait de t'aider, putain."
    iris colere "Et il vous a demandé d'arrêter. Vous l'avez entendu. Ce n'est pas parce qu'on pense savoir ce qui arrive à quelqu'un qu'on peut décider à sa place."
    "Sael baisse un instant les yeux. Ryn ouvre la bouche, mais Iris se tourne déjà vers l'écran."
    $ hideGroup()
    play sound sfx_announce
    show screen kami_broadcast_ui
    scene bg_diffusion_professeur at adaptive_fullscreen with dissolve
    $ bc_show("iris", "raison")
    iris raison "Kami. Les dossiers médicaux des enfants, les renseignements sur leurs parents, les traitements qu'ils suivent : ils sont concernés eux aussi ?"
    $ bc_hide()
    kami "L'amendement ne contient aucune exception pour les informations médicales ou celles des mineurs détenues par ARCHIVE."
    $ bc_show("iris", "inquiet")
    iris inquiet "Alors est-ce qu'on peut exclure ces données du texte ? On garde l'accès aux décisions publiques, mais les informations médicales restent protégées."
    $ bc_hide()
    kami "Non. Les propositions déposées le premier jour sont définitives. Vous votez sur celle qui a été tirée au sort."
    $ bc_show("iris", "colere")
    iris colere "Tu nous demandes donc de choisir entre les deux alors qu'on pourrait très bien les séparer."
    $ bc_hide()
    kami "Je vous demande de voter sur votre propre proposition. Ce n'est pas moi qui ai écrit cette phrase."
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("iris", "inquiet", .20), ("julian", "raison", .43), ("mara", "neutre", .66), ("tomas", "raison", .87)])
    julian raison "Iris, attends. Pense aussi aux familles qui attendent des réponses depuis des mois. On ne va peut-être pas avoir une autre occasion de leur donner les documents."
    iris fatigue "Je sais. Et ça m'emmerde. Mais je vois des gens qui m'ont confié des choses justement parce que personne d'autre n'était censé les apprendre. Je peux pas décider aujourd'hui que leurs voisins auront le droit de tout lire."
    mara neutre "Je voudrais quand même qu'on sache ce qu'elle nous cache. Mais j'aimerais aussi qu'on arrête de parler comme si quelqu'un qui veut garder une partie de sa vie pour lui avait forcément quelque chose à se reprocher."
    tomas raison "Les deux positions sont défendables. Le problème, c'est que le texte ne nous permet pas de choisir séparément. Il faut prendre une décision sur ce texte précis, pas sur celui qu'on aurait aimé avoir."
    "Iris reste devant son pupitre sans répondre. Julian la regarde encore quelques secondes, puis se rassoit."
    $ hideGroup()
    $ showGroup([("elen", "inquiet", .25), ("lysa", "neutre", .52), ("noam", "reflexion", .79)])
    elen inquiet "On peut vraiment pas faire un deuxième vote après ? Un truc juste sur les rapports ?"
    lysa neutre "Pas si personne l'a proposé le premier jour. Ça aurait été bien de le savoir avant."
    "Elen relit la proposition en silence. Pour la première fois depuis le début du débat, personne ne cherche à remplir le silence."
    $ hideGroup()
    jump j15_vote_archive_ballot

label j15_vote_archive_ballot:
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
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("julian", "agace", .18), ("ryn", "colere", .43), ("tomas", "raison", .66), ("nyra", "raison", .87)])
    julian agace "On y était presque. Je sais même pas quand on aura une autre occasion pareille."
    ryn colere "Bon, qui a voté contre ? On a passé une heure à discuter, j'aimerais au moins savoir qui nous a bloqués."
    nyra raison "Non. Les bulletins sont secrets. Si quelqu'un veut expliquer son vote, il le fera de lui-même. Je ne veux pas d'interrogatoire."
    tomas fatigue "On peut être déçus sans recommencer ce qui s'est passé après le dernier scrutin. Rentrez, on en reparlera quand on sera moins énervés."
    "Ryn repousse son siège et sort le premier. Julian reste devant son écran éteint."
    $ hideGroup()
    scene couloir_cafeteria at adaptive_fullscreen with dissolve
    "Je préfère ne pas traîner dans la salle. Je consulte l'heure, puis range ma tablette sans ouvrir la conversation avec Kael."
    "Je ne sais pas ce qu'il a trouvé. Après le débat, je n'ai plus envie de lui courir après pour lui demander des comptes."
    "Iris me rejoint dans le couloir."
    $ showGroup([("iris", "fatigue", .30), ("noam", "reflexion", .70)])
    iris fatigue "Noam. T'as un moment ce soir ? J'aimerais qu'on parle, mais pas ici."
    noam "Ouais. Dans ma chambre ?"
    iris neutre "D'accord. Je viendrai après avoir rangé deux trucs à l'infirmerie."
    $ hideGroup()
    scene bg_chambre at adaptive_fullscreen with fade
    "Je rentre me reposer. J'ai encore des arguments qui tournent dans ma tête, mais pour une fois je n'ai pas perdu une partie de mon après-midi."
    jump j15_vote_archive_evening

label j15_vote_archive_evening:
    $ current_period = "Soir"
    scene bg_chambre at adaptive_fullscreen with fade
    play music audio.music_friendship_02 fadein 1.5 fadeout .6
    "Quelqu'un frappe à la porte. Je reconnais Iris avant même d'avoir fini de l'ouvrir."
    $ showGroup([("iris", "fatigue", .30), ("noam", "neutre", .70)])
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
    iris raison "Je pensais que je pourrais voter pour. Même ce matin. Mais quand tu as demandé à Sael ce qu'elle aurait fait de ton dossier, j'ai compris que j'aurais pas pu expliquer mon vote aux gens que j'ai soignés. J'en connais qui auraient eu honte de sortir de chez eux si leurs voisins avaient appris certaines choses."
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
            noam "Je vais garder le reste pour demain. On peut aller voir ce qu'il reste à la cafétéria."
            iris neutre "Pas de souci. Je passerai prendre quelque chose en repartant."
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
    scene couloir_cafeteria at adaptive_fullscreen with dissolve
    "Je sors chercher un verre d'eau avant de me coucher. Il y a encore de la lumière derrière le comptoir de la cafétéria."
    scene cafeteria2 at adaptive_fullscreen with dissolve
    $ showGroup([("nyra", "reflexion", .28), ("noam", "neutre", .70)])
    nyra raison "Goumi, tu peux me redonner la quantité restante, s'il te plaît ? Pas celle de la livraison. Celle du stock actuel."
    goumi vide "Les quantités affichées correspondent à mon dernier relevé."
    nyra reflexion "Tu as bien intégré ce qu'on a reçu hier ?"
    goumi vide "Oui."
    noam reflexion "Un problème ?"
    nyra raison "Je pensais qu'on avait davantage de marge. Je vais reprendre l'inventaire demain matin avec les bordereaux. Ça peut attendre."
    noam "D'accord. Bonne nuit."
    nyra neutre "Bonne nuit, Noam."
    $ hideGroup()
    scene bg_chambre at adaptive_fullscreen with fade
    stop music fadeout 2.0
    $ current_period = "Nuit"
    "Je pose le verre sur mon bureau, à côté du sac. Je me dis que je devrais essayer de retrouver celui qui me l'a laissé."
    "Demain. Pour l'instant, j'ai juste envie de dormir."
    scene black with dissolve
    $ j15_vote_completed = True
    $ roadmap_complete("j15_archive_rejected")
    $ roadmap_complete("day_15_0_1_1_0")
    # Ne pas converger vers J16 de L'Origine : ce jour suppose l'ouverture d'ARCHIVE.
    call screen j15_archive_end_preview
    return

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
            text _("Vous avez découvert une nouvelle chronologie. La suite à partir du jour 16 est en cours de développement.") size 27 color "#E1EDF5" xmaximum 900
            textbutton _("RETOURNER AU MENU PRINCIPAL") style "kd_evolution_button" xalign .5 action MainMenu(confirm=False)
