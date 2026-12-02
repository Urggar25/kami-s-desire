# Refonte Tomas — canon J26-J30.
# En coulisses : l'Éidon de Nyra a hérité du relais et de l'équipage.
# Extraction prévue J28 ; son arrestation déclenche le secours J29.
# A2 : tous les rescapés sont envoyés sur Keyper-II, à l'initiative de Nyra,
# pour être confrontés à l'esclavage des Éidons. Ne pas l'expliquer au joueur.
default kd_tomas_verdict = "sael"
default kd_tomas_secret = False
default kd_tomas_release = False
default kd_tomas_ending = ""
default kd_tomas_trial_done = False
default kd_tomas_knocks = 0

init 11 python:
    refutation_register(
        "kd_tomas_secret_badge", title=_("CONTRE-ENQUÊTE — LE RELEVÉ"), bg="bg_conclave",
        statements=[
            ("nyra", "raison", _("Je n'ai jamais vu ce montage. [[Kael nous a tout expliqué]].")),
            ("kael", "reflexion", _("Je n'ai parlé que de [[l'accès et de la branche]].")),
            ("nyra", "neutre", _("Mon badge a pu être emprunté. [[Je n'ai pas quitté ma chambre]].")),
            ("iris", "raison", _("La marque blanche était dans [[mon exemplaire privé]].")),
            ("sael", "fatigue", _("J'ai signé pour un lot, pas pour [[chaque récipient de la station]].")),
        ],
        fragments=[("scelle", _("Compte rendu scellé : le repère blanc")), ("badge", _("Journal d'accès : badge de Nyra")), ("plante", _("Registre des livraisons")), ("verrou", _("Verrou de la chambre")), ("flacon", _("Flacon de somnifères"))],
        solution={(0, 0): "scelle"}, lives=3, line_time=7.0,
    )
    INVESTIGATION_ENTRIES.update({
        "j26_trial_plaque": {"category": "preuves", "title": "PLAQUE DANS LE CONDUIT", "desc": "Un dispositif étranger à l'installation a été trouvé dans le conduit desservant la chambre d'Elen.", "day": "J26", "origin": "MAINTENANCE", "status": "PHOTOGRAPHIE", "manual_only": True, "photo_source": "bg_conduit_reseau"},
        "j26_trial_residus": {"category": "preuves", "title": "RÉCIPIENT ET RÉSIDUS", "desc": "Le récipient découvert derrière la plaque contient des résidus végétaux. Iris a demandé l'isolement du secteur.", "day": "J26", "origin": "MAINTENANCE", "status": "PHOTOGRAPHIE", "manual_only": True, "photo_source": "bg_conduit_reseau"},
        "j26_trial_scelle": {"category": "preuves", "title": "COMPTE RENDU PRIVÉ DE KAEL", "desc": "Un trait blanc forme un triangle sous le récipient. Cette observation ne figure pas dans le rapport public : seuls Kael, Lysa, Noam et Iris ont eu accès au détail.", "day": "J26", "origin": "MAINTENANCE", "status": "CONFIRMÉ", "manual_only": True},
        "j26_trial_badge": {"category": "preuves", "title": "RELEVÉ D'ACCÈS TECHNIQUE", "desc": "Le journal de la nuit associe l'ouverture de l'accès à l'autorisation de Nyra. Le relevé du badge seul n'identifie pas son porteur.", "day": "J26", "origin": "MAINTENANCE", "status": "CONFIRMÉ", "manual_only": True},
        "j26_trial_stock": {"category": "preuves", "title": "REGISTRE DE L'INFIRMERIE", "desc": "Sael a signé la réception d'un lot comprenant des échantillons botaniques et emprunté du matériel. La provenance du récipient découvert reste incertaine.", "day": "J26", "origin": "INFIRMERIE", "status": "À VÉRIFIER", "manual_only": True},
        "j26_trial_signal": {"category": "anomalies", "title": "SIGNAL NON IDENTIFIÉ", "desc": "Le petit appareil vu avec Tomas a disparu. Le pupitre d'observation conserve la trace d'un signal faible dont la destination est inconnue.", "day": "J26", "origin": "OBSERVATION", "status": "À VÉRIFIER", "manual_only": True},
        "j26_trial_session": {"category": "preuves", "title": "VALIDATION DE SESSION", "desc": "Une seconde validation indépendante apparaît sur la session personnelle de Nyra après l'ouverture de l'accès. Cette trace renforce la contradiction relevée au procès.", "day": "J26", "origin": "JOURNAL LOCAL", "status": "CONFIRMÉ", "manual_only": True},
        "j28_trial_nyra_corps": {"category": "evenements", "title": "DÉCOUVERTE DU CORPS DE NYRA", "desc": "Le corps trouvé dans la chambre de Nyra semble, selon Iris, remonter à plusieurs jours. Noam et les autres lui ont pourtant parlé depuis.", "day": "J28", "origin": "DORTOIRS", "status": "CONFIRMÉ", "manual_only": True},
        "j29_trial_tenue": {"category": "anomalies", "title": "TENUE SPATIALE MANQUANTE", "desc": "Kael constate qu'une tenue manque à l'inventaire. Aucun élément ne permet d'établir la destination ou l'identité de son utilisateur.", "day": "J29", "origin": "SAS", "status": "CONFIRMÉ", "manual_only": True},
    })

# La ligne est cliquable, sans signal graphique de « choix majeur ».
# Continuer est toujours disponible ; pas de délai ni de sanction au lecteur lent.
screen kd_tomas_trial_transcript():
    modal True
    frame:
        xalign 0.5
        yalign 0.76
        xmaximum 1480
        padding (36, 24)
        background Solid("#101c29ee")
        vbox:
            spacing 14
            text _("COMPTE RENDU — DÉPOSITION DE NYRA") color "#8faabf" size 23
            text _("Sael connaissait le produit. Elle savait aussi que Tomas avait changé de chambre.") size 30
            textbutton _("Le repère blanc sur le récipient n'a rien à voir avec les livraisons."):
                text_size 30
                text_idle_color "#e7edf5"
                text_hover_color "#b6d6ef"
                background None
                hover_background Solid("#21364a")
                action Return("secret")
            text _("Je pense qu'on a suffisamment d'éléments.") size 30
            null height 8
            textbutton _("Continuer la délibération") xalign 1.0 action Return("normal")

screen kd_tomas_emergency_map():
    modal True
    frame:
        xalign 0.5
        yalign 0.48
        xmaximum 1100
        padding (36, 32)
        background Solid("#111a27f5")
        vbox:
            spacing 18
            text _("CONCLAVE — ALERTE MAXIMALE") color "#ff6d76" size 38
            text _("La pression chute dans plusieurs secteurs. Les portes de sécurité sont verrouillées.") size 27
            text _("OBSERVATION • Liaison interrompue") color "#ff8990" size 25
            text _("MAINTENANCE • Secteur isolé") color "#ff8990" size 25
            text _("INFIRMERIE • Évacuation en cours") color "#e8cb93" size 25
            text _("DORTOIRS • Dernier signal valide") color "#a8cee9" size 25
            textbutton _("Rejoindre les dortoirs") action Return("dorms")
            textbutton _("Vérifier l'infirmerie") action Return("medical")

transform kd_tomas_alarm_pulse:
    alpha 0.08
    linear 0.65 alpha 0.24
    linear 0.65 alpha 0.08
    repeat

screen kd_tomas_alarm_overlay():
    zorder 15
    add Solid("#c62e38") at kd_tomas_alarm_pulse
    text _("ALERTE • PRESSION INSTABLE"):
        xalign 0.5
        ypos 24
        size 25
        color "#ffc7c7"
        outlines [(2, "#240810", 0, 0)]

label _26_0_1_1_0_1_TRIAL_NEW:
    $ kd_tomas_verdict = "sael"
    $ kd_tomas_secret = False
    $ kd_tomas_release = False
    $ kd_tomas_ending = ""
    $ kd_tomas_trial_done = False
    $ j29a_nyra_detained = False
    $ current_period = "Après-midi"
    scene bg_maintenance at adaptive_fullscreen with dissolve
    play music "music/bgm_cold_metadata.mp3" fadein 0.6
    $ showGroup([("kael", "reflexion", 0.20), ("lysa", "inquiet", 0.48), ("noam", "fatigue", 0.78)])
    kael raison "J'ai regardé la photo de la grille. On peut inspecter le réseau depuis la maintenance."
    lysa reflexion "Et si quelqu'un a fait quelque chose dans le conduit, on pourra le voir ?"
    kael neutre "On peut au moins vérifier. Elias surveille les accès."
    $ hideGroup()
    scene bg_conduit_reseau at adaptive_fullscreen with dissolve
    "Kael éclaire l'intérieur. Je repère un objet qui ne fait pas partie de l'installation."
    noam surpris "Attends, là. C'est quoi ?"
    "Il me fait signe de ne pas y toucher. Derrière une plaque, nous découvrons un récipient contenant des résidus. Kael photographie l'ensemble et isole le secteur."
    call investigation_take_manual_photo("j26_trial_plaque", "bg_conduit_reseau", (0.55, 0.52), 2.2) from _call_kdtomas_1
    call investigation_take_manual_photo("j26_trial_residus", "bg_conduit_reseau", (0.55, 0.65), 2.2) from _call_kdtomas_2
    $ j28a_plaque = True
    $ j28a_bol = True
    "Sur le dessous du récipient, un petit trait blanc forme un triangle. Kael le note séparément : il ne figure pas sur la photo destinée au groupe."
    lysa inquiet "Tu gardes ça pour nous ?"
    kael raison "Pour Iris. Je vais lui transmettre le compte rendu complet en privé. Inutile de diffuser chaque détail avant d'avoir identifié ce truc."
    $ investigation_add("j26_trial_scelle")
    "Je conserve moi aussi une copie de la note privée. Kael me demande de ne pas la joindre aux photos destinées à tout le monde."
    $ investigation_add("j26_trial_plaque", notify=False)
    $ investigation_add("j26_trial_residus", notify=False)
    scene infirmerie2 at adaptive_fullscreen with dissolve
    $ showGroup([("iris", "fatigue", 0.18), ("sael", "reflexion", 0.41), ("lysa", "neutre", 0.64), ("noam", "inquiet", 0.86)])
    iris raison "Les constatations sont compatibles avec une intoxication. Le dispositif retrouvé rend l'hypothèse du suicide beaucoup moins plausible."
    sael inquiet "Ça ressemble à une préparation de Bulbuma. J'en ai déjà vu à Limen, mais il faudra confirmer."
    noam reflexion "Tu savais que ça pouvait être dangereux ?"
    sael raison "Bien sûr. C'est pour ça que je vous demande de ne pas y toucher."
    iris fatigue "Tomas n'a pas pu se retrouver là par hasard. Quelqu'un savait quelle chambre il occupait."
    $ j28a_bulbuma = True
    lysa inquiet "Donc quelqu'un ici l'a tué."
    "Sael ferme le dossier. Elle ne répond pas."
    $ hideGroup()
    scene bg_maintenance at adaptive_fullscreen with dissolve
    $ showGroup([("kael", "reflexion", 0.20), ("elias", "fatigue", 0.47), ("noam", "neutre", 0.76)])
    kael raison "J'ai deux relevés. Sael a signé la réception d'un lot destiné à l'infirmerie. Il comprenait des échantillons botaniques."
    elias raison "Et il y a un accès technique enregistré à deux heures dix-sept. Les identifiants sont locaux. C'est celui de Nyra."
    noam surpris "Nyra ?"
    kael neutre "Un badge, pas un visage. Elle affirme l'avoir laissé près du pupitre dans l'observation et l'avoir récupéré ce matin. N'importe qui ayant pu le prendre aurait pu l'utiliser."
    elias reflexion "On a aussi demandé le registre de la réserve. Sael a sorti un récipient pour un examen, mais rien ne dit que c'est le même."
    noam fatigue "On a vraiment pas de chance."
    kael raison "On va présenter les deux relevés. Sans en faire plus qu'ils ne disent."
    $ j29a_badge_nyra = True
    $ investigation_add("j26_trial_badge")
    $ investigation_add("j26_trial_stock")
    $ hideGroup()
    scene bg_observation at adaptive_fullscreen with dissolve
    $ showGroup([("lysa", "reflexion", 0.35), ("noam", "fatigue", 0.66)])
    "Je retourne au pupitre où Tomas travaillait hier. Le petit appareil a disparu."
    lysa reflexion "Tu m'avais parlé d'un truc qu'il avait trouvé ?"
    noam raison "Ouais. Je l'ai vu le manipuler. Il l'a reposé là. Il voulait demander à Kael ce que c'était."
    lysa neutre "Et maintenant y a plus rien."
    "Je conserve une copie du relevé de signal non identifié, sans parvenir à en comprendre l'origine."
    $ investigation_add("j26_trial_signal")
    $ j29a_signal = True
    $ j27a_appareil_absent = True
    $ hideGroup()
    $ current_period = "Soir"
    scene bg_conclave at adaptive_fullscreen with dissolve
    play music "music/bgm_tense_meeting.mp3" fadein 0.7
    call trial_intro(subtitle=_("JOUR [current_day]")) from _call_kdtomas_3
    $ showGroup([("julian", "fatigue", 0.07), ("elen", "triste", 0.155), ("iris", "fatigue", 0.24), ("noam", "inquiet", 0.325), ("ryn", "agace", 0.41), ("sael", "neutre", 0.495), ("nyra", "neutre", 0.58), ("kael", "calme", 0.665), ("lysa", "neutre", 0.75), ("elias", "fatigue", 0.835), ("mara", "fatigue", 0.92)])
    julian raison "Personne ne quitte la salle tant qu'on n'a pas pris une décision. On ne peut pas laisser quelqu'un recommencer."
    elen triste "Vous êtes vraiment sûrs qu'il ne s'est pas suicidé ?"
    iris raison "Je suis suffisamment inquiète pour qu'on traite ça comme un meurtre."
    sael fatigue "Ne confondez pas une hypothèse et une certitude."
    nyra raison "On va reprendre les faits. Laissez Iris terminer."
    julian reflexion "La porte était fermée de l'intérieur. Comment quelqu'un aurait pu entrer ?"
    call refutation_run("j29_porte") from _call_kdtomas_4
    if _return[0] == "success":
        call play_noam_interupt from _call_kdtomas_5
        noam raison "Il n'y avait pas besoin d'entrer dans la chambre."
    else:
        kael raison "Le dispositif se trouvait dans le réseau d'aération. C'est ce qui explique le verrou."
    elen inquiet "Alors le flacon ?"
    call refutation_run("j29_flacon") from _call_kdtomas_6
    if _return[0] == "success":
        call play_noam_interupt from _call_kdtomas_7
        noam raison "On n'a jamais établi qu'il avait pris des comprimés."
    else:
        iris fatigue "Le flacon ne permet pas de conclure à un suicide."
    ryn colere "Et vous allez encore nous tomber dessus à cause de cette plante ?"
    call refutation_run("j29_plante") from _call_kdtomas_8
    if _return[0] == "success":
        call play_noam_interupt from _call_kdtomas_9
        noam raison "Les livraisons circulent entre districts. Ça ne suffit pas."
    else:
        sael raison "Cette plante n'est pas propre à Limen. Vérifiez les livraisons."
    mara reflexion "D'accord. Mais il y a bien quelqu'un qui a reçu le lot."
    nyra raison "Sael. Tu l'as signé toi-même."
    sael neutre "Oui. Je suis responsable du stock médical. Qu'est-ce que tu veux que je te dise ?"
    elen inquiet "Je t'avais dit qu'on avait échangé nos chambres. Je t'avais demandé si Tomas pouvait dormir avec mes médicaments."
    sael raison "Tu m'avais demandé si c'était sans danger de lui laisser la chambre. Je t'ai dit que oui."
    julian colere "Et tu étais où cette nuit ?"
    sael fatigue "À l'infirmerie une partie du temps. Après, dans ma chambre."
    ryn agace "Ça suffit, vous êtes en train de lui mettre tout sur le dos !"
    kael raison "Le badge de Nyra a été enregistré à l'accès technique."
    nyra reflexion "Je l'ai dit à Kael. J'ai laissé mon badge dans la salle d'observation avant de rentrer. Je l'ai récupéré le matin."
    sael colere "Et tu le dis seulement maintenant ?"
    nyra raison "Non, je l'ai dit cet après-midi. Si quelqu'un l'a pris, je ne peux pas vous dire qui."
    "Kael confirme que le relevé ne suffit pas à identifier le porteur."
    mara reflexion "Et le registre de l'infirmerie, on l'oublie ?"
    sael colere "J'ai réceptionné ce qu'on m'a envoyé, Mara !"
    elias raison "Le récipient manque au stock. On ne peut pas retrouver sa trace après la sortie."
    sael fatigue "Je l'avais mis de côté pour un examen, avec d'autres affaires. Je n'ai pas passé la journée à les surveiller."
    ryn colere "Donc c'est elle qui signe les papiers et c'est elle que vous accusez ? Vous entendez ce que vous dites ?"
    julian agace "Ryn, tu l'as vue pendant toute la nuit ?"
    ryn reflexion "Non, évidemment que non !"
    julian raison "Alors laisse-la répondre."
    $ close_up("sael")
    sael fatigue "Je voulais savoir si Tomas allait bien. Hier, il était mal, j'ai essayé de le faire venir à l'infirmerie. Il a refusé."
    elen inquiet "Il m'avait dit que tu lui avais proposé de l'aider."
    sael raison "C'est tout ce que je voulais faire !"
    nyra raison "Elen, personne ne te reproche d'avoir essayé de l'aider. On doit simplement comprendre qui connaissait le changement de chambre."
    noam reflexion "Et le matériel qu'on a retrouvé ? On a quelque chose pour le relier au registre ?"
    kael raison "Pas de référence de stock exploitable sur la photo que je vous ai envoyée."
    nyra raison "Sael connaissait le produit. Elle savait aussi que Tomas avait changé de chambre."
    nyra neutre "Le repère blanc sur le récipient n'a rien à voir avec les livraisons. Je pense qu'on a suffisamment d'éléments."
    # Le mot de trop : aucun compte rendu public ne mentionne le repère blanc.
    call screen kd_tomas_trial_transcript
    if _return == "secret":
        jump _26_0_1_1_0_1_SECRET_CONFRONTATION
    jump _26_0_1_1_0_1_VERDICT_SAEL

label _26_0_1_1_0_1_SECRET_CONFRONTATION:
    call play_noam_interupt from _call_kdtomas_10
    noam reflexion "Attends, Nyra. Répète ce que tu viens de dire."
    nyra reflexion "À quel sujet ?"
    $ close_up("noam")
    noam raison "Le {k}repère blanc{/k}. Comment tu sais qu'il est blanc ?"
    kael surpris "Je ne l'ai pas mis dans le rapport public."
    nyra neutre "Tu as dû en parler pendant que tu nous expliquais le dispositif."
    iris raison "Non. J'ai le rapport complet. Il ne m'a pas demandé de le partager."
    call reactions([("kael", "surpris"), ("lysa", "inquiet"), ("elen", "surpris")]) from _call_kdtomas_11
    call refutation_run("kd_tomas_secret_badge") from _call_kdtomas_12
    if _return[0] != "success":
        "Je m'embrouille en essayant d'expliquer la contradiction. Nyra reprend la parole."
        nyra raison "Noam, on ne va pas refaire le débat sur un détail dont tu n'es même pas sûr."
        jump _26_0_1_1_0_1_VERDICT_SAEL
    call play_noam_interupt from _call_kdtomas_13
    noam raison "Tu as reconnu un détail que seuls Kael, Lysa, Iris et moi connaissions. Et ton badge est passé dans le secteur cette nuit."
    nyra raison "Ça ne prouve toujours pas que j'ai tué Tomas."
    noam colere "Alors explique-nous comment tu savais ce qu'il y avait sous le récipient !"
    lysa inquiet "Tu n'étais pas avec nous dans les conduits. Je m'en souviendrais."
    elias raison "Attendez. Je peux vérifier les sessions locales depuis la console."
    "Elias ouvre le journal. Le lecteur confirme une seconde validation liée à la session personnelle de Nyra, après l'ouverture de l'accès."
    elias surpris "C'est sa session. Elle a été validée séparément."
    $ investigation_add("j26_trial_session")
    kael raison "Nyra, il faudrait vraiment que tu nous expliques."
    "Nyra regarde le relevé. Elle ne répond pas."
    sael colere "Tu étais là, alors ? Et tu nous regardais me faire accuser depuis tout à l'heure ?"
    nyra raison "Sael, je ne t'ai jamais accusée de façon définitive."
    ryn colere "Ah, parce que tu crois qu'on allait faire quoi ?"
    noam raison "Tomas avait trouvé un appareil hier. Est-ce que c'était le tien ?"
    $ close_up("nyra")
    nyra fatigue "Je n'ai rien à ajouter."
    call cutin("elen") from _call_kdtomas_14
    elen colere "Tu m'as aidée à chercher qui l'avait tué ! Dis quelque chose !"
    nyra fatigue "Elen..."
    elen colere "Non ! Réponds-lui !"
    call reactions([("elen", "colere"), ("ryn", "agace"), ("iris", "inquiet")]) from _call_kdtomas_15
    "Nyra détourne les yeux. Personne ne reprend sa défense."
    $ kd_tomas_secret = True
    call _26_0_1_1_0_1_VERDICT_NYRA_DISCOVERED from _call_kdtomas_16
    $ kd_tomas_verdict = "nyra"
    $ j29a_nyra_detained = True
    $ j29a_accuse = "nyra"
    $ j29a_contradiction = True
    julian raison "On la garde sous surveillance. Pas de violence. On remettra les preuves aux autorités."
    sael fatigue "Je vais vérifier qu'elle ait de quoi manger et dormir."
    nyra neutre "Très bien. Je ne vais pas vous faire perdre davantage de temps."
    jump _26_0_1_1_0_1_TRIAL_CLOSE

label _26_0_1_1_0_1_VERDICT_SAEL:
    julian raison "Sael, tu connaissais le produit, le changement de chambre, et tu as eu accès au matériel. On ne peut pas faire comme si de rien n'était."
    sael colere "Vous êtes sérieux ? J'ai soigné Tomas hier !"
    ryn colere "Noam, dis-leur quelque chose !"
    noam inquiet "Je... Je ne sais pas comment expliquer les relevés."
    call cutin("ryn") from _call_kdtomas_17
    ryn colere "Tu plaisantes ? C'est toi qui as fait le dossier !"
    iris raison "On peut la surveiller, mais on n'a pas de preuve qui permette de la déclarer coupable."
    mara agace "Et si on laisse passer quelqu'un qui a tué Tomas, on fait quoi ?"
    sael colere "Je suis encore dans cette salle, Mara !"
    "Sael se lève. Ryn fait de même. Kael se place entre eux et Julian."
    call reactions([("sael", "colere"), ("ryn", "colere"), ("elen", "inquiet")]) from _call_kdtomas_18
    nyra raison "On ne va pas la condamner définitivement. On peut la surveiller jusqu'au retour."
    elen triste "Je veux juste que ça s'arrête."
    sael fatigue "D'accord. Faites ce que vous voulez. Mais quand vous vous rendrez compte de votre erreur, ne venez pas me dire que vous n'aviez pas le choix."
    $ kd_tomas_verdict = "sael"
    $ j29a_accuse = "sael"
    $ j29a_nyra_detained = False
    jump _26_0_1_1_0_1_TRIAL_CLOSE

label _26_0_1_1_0_1_TRIAL_CLOSE:
    $ kd_tomas_trial_done = True
    $ j26_alt_boycott = True
    # Le verdict est une décision de sûreté du groupe, pas une exécution de Kami.
    $ hideGroup()
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    show screen kami_broadcast_ui
    kami "Oh ! Vous organisez des procès maintenant ? Amusant. Et votre vote de demain ?"
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ showGroup([("julian", "fatigue", 0.25), ("elen", "triste", 0.50), ("noam", "fatigue", 0.76)])
    julian fatigue "On ne votera pas. Pas après ça."
    elen triste "Je veux aller dormir."
    $ hideGroup()
    scene bg_chambre at adaptive_fullscreen with dissolve
    $ current_period = "Nuit"
    "Je relis le compte rendu. Tomas ne reviendra pas, peu importe le nom qu'on vient d'y inscrire."
    stop music fadeout 0.8
    $ roadmap_complete("day_26_0_1_1_0_1")
    call end_day("27", sleeping=True) from _call_kdtomas_19
    jump _27_0_1_1_0_1_REVEIL

label _27_0_1_1_0_1_TOMAS_NEW:
    $ current_day = 27
    $ day_id = 27
    $ current_period = "Matin"
    $ roadmap_set_current("day_tomas_nyra_27" if kd_tomas_verdict == "nyra" else "day_27_0_1_1_0_1")
    scene bg_chambre at adaptive_fullscreen with dissolve
    play music "music/bgm_soft_neon_morning.mp3" fadein 0.8
    $ blink()
    "L'annonce du vote arrive. Je n'ai même pas ouvert le dossier."
    scene bg_diffusion_triste at adaptive_fullscreen with dissolve
    show screen kami_broadcast_ui
    kami "Aucun participant ? Très bien, je déclare le vote annulé. Ne venez pas vous plaindre des conséquences."
    hide screen kami_broadcast_ui
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    if kd_tomas_verdict == "nyra":
        $ showGroup([("julian", "fatigue", 0.17), ("sael", "neutre", 0.39), ("elen", "triste", 0.62), ("noam", "neutre", 0.84)])
        julian raison "Kael surveille le couloir. On a récupéré son badge."
        sael raison "Je lui apporte à manger. Je ne veux pas que quelqu'un aille lui régler son compte."
        elen fatigue "Je ne veux plus la voir."
        noam inquiet "Tu veux qu'on t'accompagne aux archives pour tes affaires ?"
        elen triste "Plus tard."
        $ hideGroup()
        $ current_period = "Après-midi"
        scene couloir_dortoir at adaptive_fullscreen with dissolve
        $ showGroup([("kael", "reflexion", 0.33), ("noam", "neutre", 0.70)])
        kael raison "Tu peux lui parler. Je reste devant la porte."
        $ hideGroup()
        scene chambre1 at adaptive_fullscreen with dissolve
        $ showGroup([("nyra", "fatigue", 0.35), ("noam", "inquiet", 0.70)])
        nyra neutre "Tu viens vérifier si je suis encore là ?"
        noam raison "Je voudrais savoir pourquoi Tomas devait mourir."
        nyra fatigue "Je ne te donnerai pas de réponse."
        noam colere "Même maintenant ?"
        nyra raison "Noam, si tu es venu pour ça, tu perds ton temps."
        pause 0.4
        nyra reflexion "Kami a confirmé le départ pour le trentième jour ?"
        noam neutre "Oui. Pourquoi ?"
        nyra neutre "D'accord. Merci."
        "Elle regarde la porte. Je comprends que la conversation est terminée."
        $ hideGroup()
        scene bg_repos at adaptive_fullscreen with dissolve
        play music "music/bgm_calm_not_peace.mp3" fadein 0.6
        $ showGroup([("iris", "fatigue", 0.24), ("lysa", "neutre", 0.50), ("noam", "inquiet", 0.76)])
        iris reflexion "Elle a dit quelque chose ?"
        noam fatigue "Elle m'a demandé quand on rentrait."
        lysa blase "Évidemment. Elle doit se demander ce qui va lui tomber dessus une fois là-bas."
        iris raison "On devrait décider de ce qu'on fait de son badge avant le départ. On ne va pas la livrer à n'importe qui."
        noam reflexion "Tu veux qu'on la remette à Kami ?"
        iris agace "J'ai dit exactement l'inverse."
        lysa inquiet "T'imagines la tête d'Elen si on lui dit qu'on veut protéger Nyra ?"
        noam fatigue "Elle a pas besoin d'entendre ça aujourd'hui."
        $ hideGroup()
        $ current_period = "Soir"
        scene bg_cafeteria at adaptive_fullscreen with dissolve
        $ showGroup([("elen", "triste", 0.24), ("julian", "fatigue", 0.49), ("noam", "neutre", 0.76)])
        elen inquiet "Il y a encore des affaires de Tomas dans ma chambre."
        noam raison "Je peux venir les chercher avec toi."
        elen triste "Non... Pas tout de suite."
        julian fatigue "On peut demander à Iris de préparer un sac. Tu n'as pas à faire ça seule."
        elen neutre "Merci. Je vais réfléchir."
        "Elle reprend son verre. Julian me fait signe de ne pas insister."
    else:
        $ showGroup([("ryn", "agace", 0.17), ("julian", "fatigue", 0.39), ("nyra", "neutre", 0.62), ("noam", "inquiet", 0.84)])
        ryn colere "Je vais lui apporter son repas. Si l'un de vous essaie de m'en empêcher, ça va mal se passer."
        julian raison "Personne ne t'en empêche."
        nyra raison "Ryn, assure-toi qu'elle puisse parler à Iris quand elle en a besoin."
        ryn agace "J'ai pas besoin que tu me dises quoi faire."
        $ hideGroup()
        $ current_period = "Après-midi"
        scene couloir_dortoir at adaptive_fullscreen with dissolve
        $ showGroup([("ryn", "agace", 0.34), ("noam", "inquiet", 0.71)])
        ryn colere "Elle veut pas te voir. Tu peux rentrer."
        noam fatigue "Je voulais juste lui parler."
        ryn raison "Tu pouvais lui parler hier, avant de la laisser enfermer."
        $ hideGroup()
        scene bg_repos at adaptive_fullscreen with dissolve
        $ showGroup([("iris", "fatigue", 0.25), ("lysa", "neutre", 0.50), ("noam", "inquiet", 0.76)])
        iris raison "Sael a mangé ?"
        noam fatigue "Ryn me laisse pas approcher."
        lysa blase "Tu m'étonnes."
        iris agace "On doit quand même s'assurer qu'elle va bien. Je lui ai laissé des affaires. Si vous avez besoin de lui parler, attendez que je sois là."
        noam reflexion "Tu penses qu'on s'est trompés ?"
        iris fatigue "Je pense qu'on ne sait pas assez de choses pour en être sûr. Et qu'il faut éviter que quelqu'un fasse une connerie."
        lysa neutre "Ça, on aurait pu y penser hier."
        noam fatigue "Ouais."
        $ hideGroup()
        $ current_period = "Soir"
        scene bg_observation at adaptive_fullscreen with dissolve
        play music "music/bgm_calm_not_peace.mp3" fadein 0.6
        $ showGroup([("nyra", "neutre", 0.35), ("noam", "fatigue", 0.68)])
        nyra reflexion "Tu fais quoi en rentrant ?"
        noam neutre "Je vais chercher Juliette. Et toi ?"
        nyra sourire "J'ai quelques personnes à retrouver."
        noam reflexion "Ça fait longtemps que tu les as pas vues ?"
        nyra neutre "Assez, oui."
        noam fatigue "J'espère qu'on pourra enfin avoir une vie normale."
        nyra raison "Je te le souhaite."
        "Elle termine son verre, me demande si je veux le reste, puis part ranger sa tablette. Je reste encore un peu devant la Terre."
    $ hideGroup()
    $ current_period = "Nuit"
    scene bg_chambre at adaptive_fullscreen with dissolve
    stop music fadeout 0.8
    $ roadmap_complete("day_tomas_nyra_27" if kd_tomas_verdict == "nyra" else "day_27_0_1_1_0_1")
    call end_day("28", sleeping=True) from _call_kdtomas_20
    jump _28_0_1_1_0_1_REVEIL

label _28_0_1_1_0_1_TOMAS_NEW:
    $ current_day = 28
    $ day_id = 28
    $ current_period = "Matin"
    $ roadmap_set_current("day_tomas_nyra_28" if kd_tomas_verdict == "nyra" else "day_28_0_1_1_0_1")
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    play music "music/bgm_calm_not_peace.mp3" fadein 0.6
    if kd_tomas_verdict == "nyra":
        $ showGroup([("kael", "reflexion", 0.22), ("elias", "fatigue", 0.47), ("noam", "neutre", 0.76)])
        kael raison "J'ai des relevés incomplets depuis cette nuit."
        elias reflexion "Les consoles se contredisent. C'est la première fois que je vois ça."
        noam inquiet "C'est encore un problème de brouilleurs ?"
        kael neutre "Pas ceux de nos chambres. Ça vient de l'extérieur."
        $ hideGroup()
        $ current_period = "Après-midi"
        scene bg_observation at adaptive_fullscreen with dissolve
        $ showGroup([("kael", "inquiet", 0.32), ("noam", "inquiet", 0.70)])
        "Sur l'écran, des zones entières du relevé disparaissent puis reviennent."
        kael raison "Je n'arrive même plus à confirmer si un signal est réel."
        $ hideGroup()
        scene bg_diffusion_colere at adaptive_fullscreen with dissolve
        show screen kami_broadcast_ui
        kami "La salle d'observation est temporairement fermée. Il est inutile de chercher à y accéder."
        hide screen kami_broadcast_ui
        scene chambre1 at adaptive_fullscreen with dissolve
        "Kael me laisse parler à Nyra dans la chambre surveillée."
        $ showGroup([("nyra", "neutre", 0.35), ("noam", "inquiet", 0.70)])
        noam reflexion "T'as entendu l'annonce ?"
        nyra neutre "Oui."
        "Elle semble moins tendue qu'hier. Je n'arrive pas à comprendre pourquoi."
        noam inquiet "Tu connais ces perturbations ?"
        nyra raison "Kael t'a dit ce qu'il en pensait ?"
        noam reflexion "Il n'arrive pas à les identifier."
        nyra neutre "Alors ne te précipite pas vers la salle d'observation. Attends que ça se calme."
        noam fatigue "Tu sais quelque chose."
        nyra raison "Je sais que vous êtes tous épuisés, et que tu essaies de trouver un sens à tout ce qui arrive. Ça ne veut pas dire que tout est lié."
        "Kael frappe à la porte pour me demander de sortir."
        $ hideGroup()
        $ current_period = "Soir"
        scene bg_conclave at adaptive_fullscreen with dissolve
        play music "music/bgm_tense_meeting.mp3" fadein 0.6
        $ showGroup([("julian", "agace", 0.12), ("kael", "inquiet", 0.31), ("mara", "neutre", 0.50), ("lysa", "inquiet", 0.69), ("noam", "neutre", 0.88)])
        julian raison "On nous a interdit d'entrer dans l'observation. Kael, ça peut compromettre le départ ?"
        kael reflexion "Je n'ai pas accès aux relevés complets. Je veux pas vous raconter n'importe quoi."
        mara agace "Elle va bien finir par nous dire ce qu'il se passe, non ?"
        lysa blase "Tu veux aller lui demander gentiment ?"
        noam raison "On peut au moins garder les tablettes chargées. Si une annonce arrive pendant la nuit, on se prévient."
        kael neutre "Bonne idée. Je vais encore vérifier les consoles auxquelles j'ai accès."
        "Julian le retient par le bras."
        julian inquiet "Ne te fais pas enfermer là-bas."
        kael fatigue "Je vais faire attention."
        $ hideGroup()
    else:
        $ showGroup([("lysa", "neutre", 0.25), ("elen", "fatigue", 0.50), ("noam", "neutre", 0.76)])
        noam reflexion "Nyra est pas venue ?"
        lysa fatigue "Pas vue. Elle dort peut-être."
        elen triste "Je vais finir mes affaires. Je n'ai plus envie de rester ici."
        $ hideGroup()
        $ current_period = "Après-midi"
        scene bg_observation at adaptive_fullscreen with dissolve
        $ showGroup([("kael", "reflexion", 0.35), ("noam", "neutre", 0.69)])
        noam reflexion "T'as croisé Nyra ?"
        kael neutre "Non, pas aujourd'hui. Tu lui as envoyé un message ?"
        noam raison "Je vais essayer."
        "Je lui écris pour lui demander si elle veut dîner avec nous. L'écran reste sans réponse."
        $ hideGroup()
        scene bg_archive at adaptive_fullscreen with dissolve
        $ showGroup([("julian", "reflexion", 0.35), ("noam", "inquiet", 0.70)])
        julian reflexion "Nyra ? Non. Je suis ici depuis midi."
        noam fatigue "J'ai regardé dans la salle d'observation. Elle est nulle part."
        julian raison "Elle a peut-être juste besoin d'être seule. Ça t'est pas arrivé depuis qu'on est ici ?"
        noam neutre "Si. Enfin, elle m'avait dit qu'on se reverrait ce soir."
        julian fatigue "Envoie-lui un message."
        noam agace "C'est fait."
        julian reflexion "Bon, je te préviens si je la vois."
        $ hideGroup()
        scene bg_repos at adaptive_fullscreen with dissolve
        $ showGroup([("iris", "fatigue", 0.35), ("noam", "inquiet", 0.70)])
        noam reflexion "Elle est pas passée à l'infirmerie ?"
        iris neutre "Pas devant moi. Tu veux que j'aille voir avec toi ?"
        noam fatigue "Je vais attendre le dîner. Si elle vient pas, je passerai à sa chambre."
        iris reflexion "D'accord. Mais tu me préviens si quelque chose ne va pas."
        $ hideGroup()
        scene bg_cafeteria at adaptive_fullscreen with dissolve
        $ current_period = "Soir"
        $ showGroup([("lysa", "inquiet", 0.35), ("noam", "inquiet", 0.69)])
        lysa reflexion "Toujours rien ?"
        noam fatigue "Non. Je vais voir sa chambre."
        lysa inquiet "Je viens avec toi."
        $ hideGroup()
        scene couloir_dortoir at adaptive_fullscreen with dissolve
        stop music fadeout 1.0
        $ kd_tomas_knocks = 0
        while kd_tomas_knocks < 3:
            play sound "audio/sfx_knock.mp3"
            $ kd_tomas_knocks += 1
            if kd_tomas_knocks == 1:
                noam neutre "Nyra ? C'est Noam. Tu viens manger ?"
            else:
                noam inquiet "Nyra, réponds-moi, s'il te plaît."
            pause 0.8
            "Aucune réponse."
            if kd_tomas_knocks < 3:
                menu:
                    "Frapper à nouveau":
                        pass
                    "Aller chercher Kael":
                        $ kd_tomas_knocks = 3
        $ showGroup([("lysa", "inquiet", 0.20), ("kael", "reflexion", 0.48), ("noam", "inquiet", 0.76)])
        kael reflexion "Vous êtes sûrs qu'elle est dedans ?"
        noam inquiet "Non. Mais elle répond pas depuis ce matin."
        lysa raison "On devrait vérifier."
        "Kael appelle Nyra une dernière fois avant d'examiner le boîtier."
        pause 0.8
        play sound "audio/sfx_knock.mp3"
        play sound "audio/sfx_metal_open.mp3"
        "Il finit par débloquer la porte. Une odeur inhabituelle nous oblige à reculer."
        $ hideGroup()
        scene chambre1 at adaptive_fullscreen with creep_diss
        "Le lit est défait. Une armoire est entrouverte. Quelque chose dépasse du compartiment inférieur."
        "Kael s'approche, puis s'immobilise."
        kael "Noam... Reste là."
        "Je le contourne malgré lui. Je reconnais les vêtements. Puis le visage."
        call impact_fx("critical") from _call_kdtomas_21
        with hpunch
        scene black with dissolve
        pause 0.6
        noam "Nyra ?"
        "Kael me fait sortir. Lysa appelle Iris."
        scene couloir_dortoir at adaptive_fullscreen with dissolve
        play music "music/bgm_cold_metadata.mp3" fadein 1.0
        $ showGroup([("iris", "inquiet", 0.22), ("kael", "fatigue", 0.49), ("noam", "inquiet", 0.77)])
        iris raison "Vous n'avez rien touché ?"
        kael fatigue "Non."
        noam inquiet "Hier soir, on était ensemble dans l'observation."
        "Iris reste longtemps à l'intérieur. Quand elle revient, elle me demande de répéter."
        iris inquiet "Tu es certain que c'était hier ?"
        noam colere "Oui ! On a parlé du retour sur Terre !"
        iris fatigue "Noam, écoute-moi. Son corps présente des changements qui ne correspondent pas à un décès récent."
        noam surpris "Quoi ?"
        iris inquiet "Elle est morte depuis plusieurs jours."
        $ investigation_add("j28_trial_nyra_corps", notify=False)
        call reactions([("noam", "surpris"), ("kael", "surpris")]) from _call_kdtomas_22
        $ hideGroup()
        stop music fadeout 0.2
        scene black with fade
        pause 1.2
    $ current_period = "Nuit"
    $ roadmap_complete("day_tomas_nyra_28" if kd_tomas_verdict == "nyra" else "day_28_0_1_1_0_1")
    call end_day("29", sleeping=True) from _call_kdtomas_23
    jump _29_0_1_1_0_1_REVEIL

label _29_0_1_1_0_1_TOMAS_NEW:
    $ current_day = 29
    $ day_id = 29
    $ current_period = "Matin"
    $ roadmap_set_current("day_tomas_nyra_29" if kd_tomas_verdict == "nyra" else "day_29_0_1_1_0_1")
    if kd_tomas_verdict == "nyra":
        jump _29_0_1_1_0_1_TOMAS_ASSAULT
    scene bg_conclave at adaptive_fullscreen with dissolve
    play music "music/bgm_tense_meeting.mp3" fadein 0.7
    $ showGroup([("julian", "fatigue", 0.08), ("ryn", "colere", 0.19), ("elen", "triste", 0.30), ("iris", "inquiet", 0.41), ("noam", "fatigue", 0.52), ("kael", "reflexion", 0.63), ("lysa", "inquiet", 0.74), ("elias", "fatigue", 0.85), ("mara", "fatigue", 0.94)])
    iris raison "Je ne peux pas donner une heure exacte. Mais le corps était déjà mort avant notre réunion."
    julian surpris "C'est impossible. Elle était à côté de moi !"
    elen inquiet "Elle m'a aidée à chercher Tomas..."
    ryn colere "Et Sael ? Vous avez oublié Sael ?"
    noam fatigue "On va la libérer."
    julian reflexion "On n'a toujours pas compris ce qui s'est passé."
    noam colere "Justement ! On ne peut plus prétendre que le procès était fiable !"
    ryn colere "Fallait y penser avant de l'enfermer !"
    "Je ne trouve rien à lui répondre."
    mara fatigue "On est tous restés assis quand on l'a fait enfermer. Arrêtez de lui mettre ça sur le dos à lui tout seul."
    julian inquiet "Et pour Tomas ? On va dire quoi à sa famille ?"
    elen triste "On va dire qu'on sait pas. On sait rien."
    iris raison "Il faut arrêter de faire comme si on pouvait rendre un verdict sans comprendre ce qui s'est passé."
    noam fatigue "Kael, on peut ouvrir sa chambre ?"
    kael neutre "Oui. Je viens avec vous."
    $ hideGroup()
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    $ showGroup([("ryn", "agace", 0.20), ("sael", "fatigue", 0.48), ("noam", "inquiet", 0.76)])
    "Ryn serre Sael dans ses bras. Elle reste d'abord immobile, puis lui demande de la lâcher."
    noam fatigue "Sael... Je suis désolé."
    sael neutre "Je sais que tu l'es. Mais j'ai besoin d'être seule."
    ryn agace "T'as entendu."
    $ hideGroup()
    $ current_period = "Après-midi"
    scene bg_sas at adaptive_fullscreen with dissolve
    $ showGroup([("kael", "inquiet", 0.31), ("noam", "inquiet", 0.70)])
    kael raison "Il manque une tenue spatiale. Je n'ai pas retrouvé de trace exploitable du départ."
    $ investigation_add("j29_trial_tenue")
    noam inquiet "Donc quelqu'un est sorti ?"
    kael fatigue "C'est possible. Je ne peux pas te dire qui ni comment cette personne aurait quitté la station."
    "Je lui demande de montrer l'inventaire à Iris. Personne ne prononce le nom de Nyra."
    $ hideGroup()
    scene bg_diffusion_einstein at adaptive_fullscreen with dissolve
    show screen kami_broadcast_ui
    kami "Vos accusations concernent des événements que je ne suis pas en mesure de confirmer. Le départ est maintenu."
    hide screen kami_broadcast_ui
    scene bg_repos at adaptive_fullscreen with dissolve
    $ showGroup([("lysa", "inquiet", 0.32), ("noam", "fatigue", 0.68)])
    lysa inquiet "On lui a parlé. On lui a fait confiance. Si on avait pas ouvert cette porte..."
    noam fatigue "On ne l'aurait jamais su."
    lysa neutre "Ouais."
    "Je la regarde. Pendant une seconde, je me demande pourquoi elle détourne les yeux. J'ai honte de cette pensée."
    $ hideGroup()
    $ current_period = "Soir"
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    $ showGroup([("elen", "triste", 0.23), ("sael", "fatigue", 0.49), ("noam", "inquiet", 0.75)])
    "Sael s'apprête à partir quand Elen lui demande d'attendre."
    elen fatigue "Je sais que ça change rien. Mais je suis désolée."
    sael fatigue "Je sais, Elen."
    elen inquiet "Je voulais tellement savoir qui avait tué Tomas..."
    sael raison "Moi aussi. C'est pour ça que ça m'a fait aussi mal."
    noam fatigue "Je vais transmettre les documents. Au moins, ils auront les originaux."
    sael neutre "Fais-le. Mais ne dis pas que tu as trouvé le coupable. On ne sait toujours pas."
    "Elle prend son plateau et s'éloigne. Elen a les yeux rouges. Je ne lui demande pas si elle va bien."
    $ hideGroup()
    jump _29_0_1_1_0_1_TOMAS_END_DAY

label _29_0_1_1_0_1_TOMAS_ASSAULT:
    scene bg_observation at adaptive_fullscreen with dissolve
    play music "music/bgm_tense_meeting.mp3" fadein 0.5
    $ showGroup([("kael", "inquiet", 0.24), ("elias", "surpris", 0.49), ("noam", "inquiet", 0.77)])
    kael inquiet "Regardez l'écran. Les contacts apparaissent partout."
    elias surpris "C'est des vaisseaux ?"
    "Une lumière traverse le hublot. L'image du relevé devient blanche."
    with hpunch
    $ hideGroup()
    scene bg_diffusion_colere at adaptive_fullscreen with dissolve
    show screen kami_broadcast_ui
    kami "Intrusion extérieure. Éloignez-vous des hublots. Mes installations orbitales prennent en charge l'interception."
    hide screen kami_broadcast_ui
    scene bg_observation at adaptive_fullscreen with dissolve
    show screen kd_tomas_alarm_overlay
    play sound "audio/sfx_metal_creak.mp3"
    "Les alarmes couvrent la voix de Kael. Sur le moniteur, la flotte se confond avec des nuages d'interférences. Les tirs de Kami n'arrêtent pas sa progression."
    call impact_fx("critical") from _call_kdtomas_24
    with vpunch
    $ showGroup([("kael", "inquiet", 0.35), ("noam", "inquiet", 0.70)])
    kael colere "Noam ! Sors de là !"
    $ hideGroup()
    scene couloir_maintenance at adaptive_fullscreen with dissolve
    "Une porte coupe automatiquement le couloir. De l'autre côté, une alarme de pression se déclenche."
    "La tablette signale une perte de contact avec plusieurs salles. Je cherche où aller."
    call screen kd_tomas_emergency_map
    if _return == "medical":
        scene infirmerie2 at adaptive_fullscreen with dissolve
        $ showGroup([("iris", "inquiet", 0.22), ("elen", "triste", 0.48), ("noam", "inquiet", 0.76)])
        iris colere "Je peux pas rester ici ! Elen, prends ce sac, on rejoint les autres !"
        elen inquiet "Qu'est-ce qu'ils veulent ?!"
        noam raison "J'en sais rien. Il faut quitter cette section."
        $ hideGroup()
    scene couloir_maintenance at adaptive_fullscreen with dissolve
    play sound "audio/sfx_metal_clank.mp3"
    "Je retrouve Elias et Mara devant une porte qui refuse de s'ouvrir."
    $ showGroup([("elias", "inquiet", 0.25), ("mara", "agace", 0.49), ("noam", "inquiet", 0.76)])
    mara colere "Elias, laisse tomber !"
    elias inquiet "Mais le couloir est fermé de l'autre côté aussi !"
    noam colere "Venez avec moi ! La tablette dit qu'on peut encore accéder aux dortoirs."
    mara raison "Et ceux qui sont restés dans les salles fermées ?"
    elias fatigue "Kael est en train de faire le tour. Je lui ai envoyé les derniers emplacements."
    "Une seconde secousse traverse le sol. Elias lâche son outil. Mara le tire vers elle."
    call impact_fx("critical") from _call_kdtomas_25
    $ hideGroup()
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    "Des voix inconnues résonnent à l'autre bout du couloir. Je vois deux silhouettes en tenue de protection, armes à la main. Elles font signe aux représentants de se diriger vers un secteur encore accessible."
    "Je recule. Julian me pousse contre le mur pour éviter la foule."
    "???" "Par ici ! On évacue ! Ne restez pas dans le couloir !"
    "Quelqu'un essaie de leur demander ce qu'ils veulent. La personne armée lui fait signe d'avancer sans répondre."
    $ showGroup([("julian", "colere", 0.31), ("noam", "inquiet", 0.70)])
    julian colere "Bouge ! On peut pas rester ici !"
    noam inquiet "Et Nyra ? Elle est encore enfermée !"
    julian raison "Kael est allé chercher les autres. Je sais pas où il est !"
    "La porte de la chambre surveillée reste verrouillée. J'entends Nyra frapper de l'intérieur."
    $ hideGroup()
    nyra "Noam ?! Ouvre-moi !"
    noam "Qu'est-ce que tu sais ?!"
    nyra "Je peux nous sortir d'ici. Mais pas si je reste enfermée !"
    jump _29_0_1_1_0_1_TOMAS_RELEASE_CHOICE

label _29_0_1_1_0_1_TOMAS_RELEASE_CHOICE:
    menu (screen="critical_choice", noam_expr="hesitation"):
        "D'accord. Je te libère, mais tu aides les autres.":
            $ kd_tomas_release = True
            $ roadmap_unlock("critical_choice_tomas_release")
            $ roadmap_complete("critical_choice_tomas_release")
            "Je prends le temps d'appeler Kael. Il me confirme que la chambre peut être ouverte avec l'autorisation de secours. La porte se déverrouille."
            $ showGroup([("nyra", "neutre", 0.34), ("noam", "inquiet", 0.70)])
            nyra raison "Merci. Reste avec moi. On va récupérer tout le monde."
        "Non. Tu nous as déjà menti. Je ne peux pas te faire confiance.":
            $ kd_tomas_release = False
            $ roadmap_unlock("critical_choice_tomas_release")
            $ roadmap_complete("critical_choice_tomas_release")
            nyra colere "Noam ! Tu ne comprends pas ce qui se passe !"
            noam inquiet "Je vais chercher les autres. Kael reviendra pour toi."
            "Je m'éloigne. Derrière moi, Nyra continue de frapper."
    $ hideGroup()
    scene bg_sas at adaptive_fullscreen with dissolve
    "Les assaillants ont rassemblé les représentants. L'un d'eux répète que la station n'est plus sûre et que nous devons embarquer."
    $ showGroup([("iris", "inquiet", 0.10), ("elen", "peur", 0.30), ("julian", "agace", 0.50), ("kael", "inquiet", 0.70), ("noam", "inquiet", 0.90)])
    iris colere "Vous nous emmenez où ?!"
    "???" "À bord. Si vous restez là, vous risquez de mourir. On vous expliquera après."
    kael inquiet "Noam, j'ai vu l'état des relevés. On ne peut pas attendre ici."
    julian colere "Et les autres ? Il manque encore des gens !"
    "???" "Ils embarquent de l'autre côté. On vérifie les listes."
    if kd_tomas_release:
        "Nyra se trouve avec ceux qui organisent l'évacuation. Je l'entends leur demander de ne laisser personne derrière."
    else:
        "Deux personnes arrivent avec Nyra. Elle me regarde un instant, puis se détourne."
    elen peur "Noam, viens !"
    "Je reconnais Iris et Elen au milieu du groupe. Julian essaie de compter tout le monde."
    $ hideGroup()
    elen "Noam !"
    "Je tends la main vers elle. Une nouvelle secousse nous projette au sol."
    call impact_fx("critical") from _call_kdtomas_26
    "Je sens un choc, puis je n'entends plus rien."
    hide screen kd_tomas_alarm_overlay
    stop music fadeout 0.2
    scene black with fade
    pause 1.0
    jump _29_0_1_1_0_1_TOMAS_END_DAY

label _29_0_1_1_0_1_TOMAS_END_DAY:
    $ current_period = "Nuit"
    $ roadmap_complete("day_tomas_nyra_29" if kd_tomas_verdict == "nyra" else "day_29_0_1_1_0_1")
    call end_day("30", sleeping=(kd_tomas_verdict != "nyra")) from _call_kdtomas_27
    jump _30_0_1_1_0_1_REVEIL

label _30_0_1_1_0_1_TOMAS_NEW:
    $ current_day = 30
    $ day_id = 30
    $ current_period = "Matin"
    $ roadmap_set_current("day_tomas_nyra_30" if kd_tomas_verdict == "nyra" else "day_30_0_1_1_0_1")
    hide screen kd_tomas_alarm_overlay
    if kd_tomas_verdict == "nyra":
        if kd_tomas_release:
            jump _30_0_1_1_0_1_PRINCESSE_NEW
        jump _30_0_1_1_0_1_KEYPER_NEW
    jump _30_0_1_1_0_1_BOUC_NEW

label _30_0_1_1_0_1_BOUC_NEW:
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    play music "music/bgm_introspective_atmosphere.mp3" fadein 0.8
    $ showGroup([("sael", "fatigue", 0.22), ("ryn", "neutre", 0.45), ("noam", "inquiet", 0.75)])
    "Sael a accepté de prendre son petit-déjeuner avec nous. Je ne trouve pas le courage de lui demander comment elle va."
    sael raison "Iris a demandé que les deux corps soient rapatriés. Elle a besoin d'aide pour les documents."
    noam neutre "Je peux m'en occuper."
    sael fatigue "Merci."
    "Ryn ne me regarde pas."
    $ hideGroup()
    scene bg_observation at adaptive_fullscreen with dissolve
    $ showGroup([("lysa", "neutre", 0.35), ("noam", "fatigue", 0.70)])
    lysa fatigue "Tu veux dire au revoir à la station ?"
    noam neutre "Non. Je cherchais juste un endroit calme."
    lysa inquiet "T'as pensé à ce qui se passerait si on avait jamais ouvert cette porte ?"
    noam fatigue "J'arrête pas d'y penser."
    lysa raison "On aurait ramené Nyra avec nous. Et on aurait laissé Sael se faire accuser."
    noam inquiet "Ouais."
    lysa neutre "Bon. On devrait y aller."
    $ hideGroup()
    scene bg_sas at adaptive_fullscreen with dissolve
    $ showGroup([("julian", "fatigue", 0.18), ("elen", "triste", 0.40), ("lysa", "inquiet", 0.62), ("noam", "fatigue", 0.84)])
    julian raison "Il manque personne ?"
    "Il vérifie la liste. Je regarde les visages. Je m'arrête sur Elen, puis Lysa."
    lysa inquiet "Quoi ?"
    noam fatigue "Rien. Désolé."
    $ hideGroup()
    scene bg_navette at adaptive_fullscreen with dissolve
    "Iris vient s'asseoir à côté de moi. Elle range sa tablette et me tend une bouteille."
    $ showGroup([("iris", "fatigue", 0.35), ("noam", "inquiet", 0.70)])
    iris neutre "T'as pas dormi, hein ?"
    noam fatigue "Non."
    iris raison "Essaie. Je te réveillerai quand on arrivera."
    "Elle me sourit. Je la regarde un peu trop longtemps."
    noam inquiet "Iris ?"
    iris reflexion "Quoi ?"
    noam fatigue "Non... Rien."
    "Je serre ma bouteille. Je ne ferme pas les yeux."
    $ hideGroup()
    $ kd_tomas_ending = "bouc"
    $ roadmap_complete("ending_tomas_bouc")
    call _30_0_1_1_0_1_TOMAS_FINISH("Le Bouc émissaire", "ENDING ALT B // JOUR 30") from _call_kdtomas_28
    return

label _30_0_1_1_0_1_PRINCESSE_NEW:
    scene black
    play music "music/bgm_cold_metadata.mp3" fadein 0.8
    "Je reprends connaissance en entendant des voix inconnues."
    scene bg_navette at adaptive_fullscreen with dissolve
    "Ce n'est pas notre navette. Des hommes et des femmes en tenue armée sont regroupés autour de moi."
    "???" "Il est réveillé. Princesse ?"
    noam "Où sont les autres ?!"
    $ showGroup([("nyra", "neutre", 0.35), ("noam", "inquiet", 0.70)])
    nyra raison "Laissez-nous."
    "Ils s'écartent immédiatement."
    noam surpris "Nyra... C'est toi qui commandes ces gens ?"
    nyra neutre "Oui."
    noam colere "Elen ? Iris ?! Où sont-ils ?"
    nyra raison "Tous les représentants ont été évacués. Ils sont à bord, pris en charge."
    noam inquiet "Le Conclave ?"
    nyra fatigue "On n'aurait pas pu vous laisser là-bas."
    noam reflexion "Et maintenant ?"
    nyra neutre "Vos amis sont évidemment libres de retourner sur Terre. Toi aussi, si c'est ce que tu veux."
    "Une voix l'appelle de nouveau depuis le couloir. Elle se tourne vers la porte."
    "???" "Princesse, on attend vos ordres."
    $ hideGroup()
    $ kd_tomas_ending = "princesse"
    $ j30a_pirate_reveal = True
    $ j30a_nyra_escaped = True
    $ roadmap_complete("ending_tomas_princesse")
    call _30_0_1_1_0_1_TOMAS_FINISH("Princesse", "ENDING ALT A1 // JOUR 30") from _call_kdtomas_29
    return

label _30_0_1_1_0_1_KEYPER_NEW:
    scene black
    "Quelqu'un m'appelle. J'ai l'impression d'avoir dormi pendant des heures."
    "???" "Noam ? Tu m'entends ?"
    pause 0.7
    # Décor provisoire : cadrage du laboratoire du DLC jusqu'à l'ajout du décor Keyper.
    scene bg_laboratoire at adaptive_fullscreen with dissolve
    play music "music/bgm_cold_metadata.mp3" fadein 0.7
    "Le plafond n'a rien à voir avec celui du Conclave. Je distingue une lumière inhabituelle, puis des installations que je ne reconnais pas. Je n'arrive même pas à savoir si je suis encore dans l'espace."
    "Un homme me tend la main. Je reconnais sa voix avant son visage."
    $ showGroup([("dg_noam", "inquiet", 0.35), ("noam", "inquiet", 0.70)])
    dg_noam inquiet "Doucement. Tu risques de tomber."
    noam surpris "Putain !"
    "Je recule. Il a mon visage. Mes vêtements. Même sa voix est la mienne."
    noam colere "T'es qui, toi ?! Où sont les autres ?!"
    dg_noam raison "Ils sont en sécurité. Je vais t'expliquer."
    noam inquiet "Où est-ce qu'on est ?!"
    dg_noam neutre "Sur Keyper."
    $ hideGroup()
    $ kd_tomas_ending = "keyper"
    $ roadmap_complete("ending_tomas_keyper")
    call _30_0_1_1_0_1_TOMAS_FINISH("Keyper", "ENDING ALT A2 // JOUR 30") from _call_kdtomas_30
    return

label _30_0_1_1_0_1_TOMAS_FINISH(title, code):
    $ roadmap_complete("day_tomas_nyra_30" if kd_tomas_verdict == "nyra" else "day_30_0_1_1_0_1")
    stop music fadeout 0.7
    scene black with fade
    call screen kd_ending_reached(title, code)
    $ _ending_screen_closed = _return
    return

label _27_0_1_1_0_1_A_ENTRY:
    $ kd_tomas_verdict = "nyra"
    $ j29a_nyra_detained = True
    jump _27_0_1_1_0_1_TOMAS_NEW

label _27_0_1_1_0_1_B_ENTRY:
    $ kd_tomas_verdict = "sael"
    $ j29a_nyra_detained = False
    jump _27_0_1_1_0_1_TOMAS_NEW

label _28_0_1_1_0_1_A_ENTRY:
    $ kd_tomas_verdict = "nyra"
    $ j29a_nyra_detained = True
    jump _28_0_1_1_0_1_TOMAS_NEW

label _28_0_1_1_0_1_B_ENTRY:
    $ kd_tomas_verdict = "sael"
    $ j29a_nyra_detained = False
    jump _28_0_1_1_0_1_TOMAS_NEW

label _29_0_1_1_0_1_A_ENTRY:
    $ kd_tomas_verdict = "nyra"
    $ j29a_nyra_detained = True
    jump _29_0_1_1_0_1_TOMAS_NEW

label _29_0_1_1_0_1_B_ENTRY:
    $ kd_tomas_verdict = "sael"
    $ j29a_nyra_detained = False
    jump _29_0_1_1_0_1_TOMAS_NEW

label _30_0_1_1_0_1_A_ENTRY:
    $ kd_tomas_verdict = "nyra"
    $ j29a_nyra_detained = True
    jump _30_0_1_1_0_1_TOMAS_NEW

label _30_0_1_1_0_1_B_ENTRY:
    $ kd_tomas_verdict = "sael"
    $ j29a_nyra_detained = False
    jump _30_0_1_1_0_1_TOMAS_NEW

label _26_0_1_1_0_1_VERDICT_NYRA_DISCOVERED:
    $ roadmap_complete("tomas_hidden_verdict")
    return
