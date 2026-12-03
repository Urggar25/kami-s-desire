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
default kd_tomas_trial_successes = 0
default kd_tomas_trial_phase = 0
default kd_tomas_trial_reconstruction = False
default kd_tomas_hidden_successes = 0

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
    refutation_register(
        "kd_tomas_p1", title=_("01/07 — LA CAUSE DU DÉCÈS"), bg="bg_conclave",
        statements=[
            ("julian", "reflexion", _("Le flacon était presque vide. [[Tomas a forcément pris les comprimés]].")),
            ("iris", "raison", _("Les premières constatations [[ne suffisent pas à établir un suicide]].")),
            ("elen", "triste", _("Ces comprimés étaient [[dans ma chambre]].")),
            ("mara", "reflexion", _("Il avait reçu [[des menaces après le vote]].")),
            ("sael", "raison", _("Le dispositif retrouvé constitue [[une autre piste sérieuse]].")),
        ],
        fragments=[("examen", _("Constatations d'Iris")), ("flacon", _("Photo du flacon")), ("verrou", _("Verrou intérieur")), ("stock", _("Registre de l'infirmerie")), ("signal", _("Signal non identifié"))],
        solution={(0, 0): "examen"}, lives=3, line_time=7.5,
    )
    refutation_register(
        "kd_tomas_p2", title=_("02/07 — LA CHAMBRE CLOSE"), bg="bg_conclave",
        statements=[
            ("julian", "raison", _("Le verrou était engagé. [[Le meurtrier devait entrer dans la chambre]].")),
            ("elias", "reflexion", _("Le verrou était [[engagé depuis l'intérieur]].")),
            ("kael", "raison", _("La plaque bloque [[le passage d'une personne]].")),
            ("lysa", "neutre", _("On a trouvé [[un dispositif inhabituel dans le réseau]].")),
            ("nyra", "raison", _("Le verrou ne permet pas [[d'identifier un suspect]].")),
        ],
        fragments=[("conduit", _("Dispositif du conduit")), ("verrou", _("Constatation du verrou")), ("annexe", _("Annexe technique de Kael")), ("examen", _("Constatations d'Iris")), ("badge", _("Journal d'accès"))],
        solution={(0, 0): "conduit"}, lives=3, line_time=7.5,
    )
    refutation_register(
        "kd_tomas_p3", title=_("03/07 — LA VÉRITABLE CIBLE"), bg="bg_conclave",
        statements=[
            ("mara", "raison", _("C'était la chambre d'Elen. [[L'installation visait forcément Elen]].")),
            ("elen", "inquiet", _("On a échangé nos chambres [[avant que je m'endorme]].")),
            ("kael", "reflexion", _("L'accès technique a été enregistré [[après ce changement]].")),
            ("sael", "raison", _("J'étais au courant [[de leur arrangement]].")),
            ("nyra", "neutre", _("Les coups à la porte de Tomas [[ont eu lieu avant l'échange]].")),
        ],
        fragments=[("chronologie", _("Chronologie des accès")), ("echange", _("Témoignage d'Elen")), ("flacon", _("Flacon d'Elen")), ("signal", _("Relevé du signal")), ("stock", _("Registre médical"))],
        solution={(0, 0): "chronologie"}, lives=3, line_time=7.5,
    )
    refutation_register(
        "kd_tomas_p4", title=_("04/07 — LES ALIBIS"), bg="bg_conclave",
        statements=[
            ("julian", "agace", _("J'étais avec Mara et Ryn. [[Ils peuvent confirmer toute ma soirée]].")),
            ("mara", "raison", _("Il est parti [[avant qu'on retourne dormir]].")),
            ("ryn", "agace", _("Je n'ai pas suivi Julian [[après son départ]].")),
            ("elen", "inquiet", _("J'ai entendu des coups [[devant la chambre de Tomas]].")),
            ("iris", "raison", _("Les coups ne nous disent pas [[qui a posé le dispositif]].")),
        ],
        fragments=[("temoins", _("Dépositions de Mara et Ryn")), ("chronologie", _("Chronologie des accès")), ("badge", _("Badge de Nyra")), ("conduit", _("Dispositif du conduit")), ("examen", _("Rapport d'Iris"))],
        solution={(0, 0): "temoins"}, lives=3, line_time=7.5,
    )
    refutation_register(
        "kd_tomas_p5", title=_("05/07 — L'ORIGINE DES PREUVES"), bg="bg_conclave",
        statements=[
            ("ryn", "colere", _("Cette plante vient de chez nous. [[Elle ne peut pas venir du stock d'ici]].")),
            ("iris", "raison", _("Sael a réceptionné [[un lot d'échantillons]].")),
            ("elias", "reflexion", _("Le récipient porte [[une référence de matériel]].")),
            ("sael", "fatigue", _("Ce matériel est accessible [[à d'autres représentants]].")),
            ("nyra", "raison", _("Il faut distinguer [[l'origine et l'utilisateur]].")),
        ],
        fragments=[("stock", _("Registre du stock")), ("reference", _("Référence du récipient")), ("flacon", _("Photo du flacon")), ("chronologie", _("Chronologie")), ("temoins", _("Dépositions du soir"))],
        solution={(0, 0): "stock"}, lives=3, line_time=7.5,
    )
    refutation_register(
        "kd_tomas_p6", title=_("06/07 — LE MOBILE ET LA DÉFENSE"), bg="bg_conclave",
        statements=[
            ("sael", "raison", _("Tomas m'a refusé un examen. [[On n'a discuté que de sa santé]].")),
            ("ryn", "inquiet", _("J'ai entendu [[une dispute au sujet du vote]].")),
            ("elen", "triste", _("Tomas ne voulait plus [[qu'on lui fasse changer d'avis]].")),
            ("nyra", "raison", _("Sael connaissait [[le changement de chambre]].")),
            ("iris", "raison", _("Un désaccord [[ne suffit pas à prouver un meurtre]].")),
        ],
        fragments=[("dispute", _("Témoignage de Ryn")), ("echange", _("Témoignage d'Elen")), ("reference", _("Référence du récipient")), ("examen", _("Rapport d'Iris")), ("badge", _("Journal d'accès"))],
        solution={(0, 0): "dispute"}, lives=3, line_time=7.5,
    )
    refutation_register(
        "kd_tomas_p7", title=_("07/07 — LA DÉLIBÉRATION"), bg="bg_conclave",
        statements=[
            ("ryn", "colere", _("C'est le badge de Nyra. [[Ça suffit à disculper Sael]].")),
            ("kael", "raison", _("On n'a pas identifié [[le porteur du badge]].")),
            ("nyra", "raison", _("Le [[repère blanc]] ne change rien à la provenance du récipient.")),
            ("iris", "fatigue", _("Le registre n'établit pas [[qui a utilisé le matériel]].")),
            ("julian", "raison", _("On doit décider [[qui garder sous surveillance]].")),
        ],
        fragments=[("stock", _("Registre du stock")), ("badge", _("Journal d'accès")), ("annexe", _("Annexe technique de Kael")), ("dispute", _("Témoignage de Ryn")), ("echange", _("Témoignage d'Elen"))],
        solution={(0, 0): "badge", (2, 0): "annexe"}, lives=3, line_time=7.5,
    )
    refutation_register(
        "kd_tomas_s1", title=_("CONTRE-ENQUÊTE — LA DÉPOSITION"), bg="bg_conclave",
        statements=[
            ("nyra", "raison", _("Je n'ai jamais vu ce montage. [[Kael nous a montré ce détail]].")),
            ("kael", "reflexion", _("J'ai transmis [[deux documents distincts]].")),
            ("iris", "raison", _("L'annexe m'a été adressée [[en privé]].")),
            ("lysa", "inquiet", _("J'étais présente [[pendant la découverte]].")),
            ("sael", "fatigue", _("Je n'ai pas vu [[la face inférieure du récipient]].")),
        ],
        fragments=[("annexe", _("Annexe technique de Kael")), ("public", _("Rapport diffusé au groupe")), ("badge", _("Journal d'accès")), ("stock", _("Registre du stock")), ("signal", _("Signal non identifié"))],
        solution={(0, 0): "public"}, lives=3, line_time=7.5,
    )
    refutation_register(
        "kd_tomas_s2", title=_("CONTRE-ENQUÊTE — L'AUTORISATION"), bg="bg_conclave",
        statements=[
            ("nyra", "raison", _("J'avais oublié mon badge. [[Quelqu'un n'avait besoin que de ce badge]].")),
            ("elias", "reflexion", _("Le journal détaillé distingue [[deux validations]].")),
            ("kael", "raison", _("La seconde utilise [[une session personnelle]].")),
            ("ryn", "agace", _("On aurait dû [[lire le journal jusqu'au bout]].")),
            ("nyra", "neutre", _("Un accès ne prouve pas [[ce que j'aurais fait ensuite]].")),
        ],
        fragments=[("session", _("Journal détaillé de validation")), ("badge", _("Journal d'accès initial")), ("stock", _("Registre du stock")), ("public", _("Rapport public")), ("signal", _("Signal non identifié"))],
        solution={(0, 0): "session"}, lives=3, line_time=7.5,
    )
    refutation_register(
        "kd_tomas_s3", title=_("CONTRE-ENQUÊTE — LE RÉCIPIENT"), bg="bg_conclave",
        statements=[
            ("nyra", "raison", _("Ce récipient [[n'a jamais été en ma possession]].")),
            ("sael", "fatigue", _("J'avais signé [[pour un retrait de matériel]].")),
            ("elias", "reflexion", _("L'archive conserve [[le destinataire de la demande]].")),
            ("iris", "raison", _("Les deux fiches partagent [[la même référence]].")),
            ("lysa", "inquiet", _("Ce n'est pas un document [[établi après le décès]].")),
        ],
        fragments=[("cession", _("Fiche originale de remise")), ("reference", _("Référence du récipient")), ("session", _("Journal détaillé")), ("annexe", _("Annexe de Kael")), ("dispute", _("Témoignage de Ryn"))],
        solution={(0, 0): "cession"}, lives=3, line_time=7.5,
    )
    refutation_register(
        "kd_tomas_s4", title=_("CONTRE-ENQUÊTE — TOMAS"), bg="bg_conclave",
        statements=[
            ("nyra", "neutre", _("Je n'avais aucune raison de lui parler. [[Je ne savais rien de ce qu'il avait trouvé]].")),
            ("noam", "reflexion", _("Tomas m'avait montré [[un appareil près du pupitre]].")),
            ("kael", "raison", _("Sa tablette contient [[un brouillon destiné à moi]].")),
            ("iris", "inquiet", _("Le message n'a [[jamais été envoyé]].")),
            ("lysa", "raison", _("Le journal local établit [[qu'une réponse lui a été envoyée]].")),
        ],
        fragments=[("message", _("Échange archivé de Tomas")), ("signal", _("Signal non identifié")), ("cession", _("Fiche de remise")), ("session", _("Journal détaillé")), ("annexe", _("Annexe de Kael"))],
        solution={(0, 0): "message"}, lives=3, line_time=7.5,
    )
    INVESTIGATION_ENTRIES.update({
        "j26_trial_public": {"category": "preuves", "title": "RAPPORT PUBLIC DE MAINTENANCE", "desc": "La face inférieure du récipient et son marquage sont absents de la version communiquée au groupe.", "day": "J26", "origin": "MAINTENANCE", "status": "CONFIRMÉ", "manual_only": True},
        "j26_trial_chronologie": {"category": "preuves", "title": "CHRONOLOGIE DU SOIR", "desc": "Elen confirme le changement de chambre avant la nuit. Le journal situe l'accès technique à 02 h 17, après cet échange. La date de pose exacte du dispositif reste inconnue.", "day": "J26", "origin": "TÉMOIGNAGES ET JOURNAL", "status": "CONFIRMÉ", "manual_only": True},
        "j26_trial_temoins": {"category": "preuves", "title": "ALIBI PARTIEL DE JULIAN", "desc": "Mara et Ryn ont passé une partie de la soirée avec Julian, puis l'ont vu partir seul.", "day": "J26", "origin": "TÉMOIGNAGES", "status": "CONFIRMÉ", "manual_only": True},
        "j26_trial_reference": {"category": "preuves", "title": "RÉFÉRENCE DU RÉCIPIENT", "desc": "Une référence lisible sur une face latérale correspond au matériel sorti du stock par Sael. Le registre visible ne donne pas le destinataire ; la signature atteste une validation, non une utilisation.", "day": "J26", "origin": "MAINTENANCE", "status": "CONFIRMÉ", "manual_only": True},
        "j26_trial_dispute": {"category": "preuves", "title": "DISPUTE AVANT LE DÉCÈS", "desc": "Ryn a entendu Sael demander à Tomas de revenir sur son refus de voter. Elle lui reprochait les conséquences des manifestations. Sael reconnaît avoir tu cette conversation.", "day": "J26", "origin": "TÉMOIGNAGE DE RYN", "status": "CONFIRMÉ", "manual_only": True},
        "j26_trial_cession": {"category": "preuves", "title": "FICHE ORIGINALE DE REMISE", "desc": "Le registre complet distingue la personne qui a validé le retrait et celle qui a reçu le récipient. Sael a signé la sortie ; Nyra a accusé réception.", "day": "J26", "origin": "ARCHIVE LOCALE", "status": "CONFIRMÉ", "manual_only": True},
        "j26_trial_message": {"category": "preuves", "title": "ÉCHANGE ARCHIVÉ DE TOMAS", "desc": "Tomas a écrit à Nyra au sujet de l'appareil trouvé. Elle lui a demandé de ne pas contacter Kael avant de lui en parler. Tomas avait préparé un brouillon destiné à Kael.", "day": "J26", "origin": "TABLETTE DE TOMAS", "status": "CONFIRMÉ", "manual_only": True},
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

# Écran historique conservé uniquement pour les sauvegardes de la version précédente.
# Le nouveau procès utilise exclusivement le moteur Réfutation en phase 7.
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
    $ kd_tomas_trial_successes = 0
    $ kd_tomas_trial_phase = 0
    $ kd_tomas_trial_reconstruction = False
    $ kd_tomas_hidden_successes = 0
    $ j29a_contradiction = False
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
    $ investigation_add("j26_trial_public", notify=False)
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
    elias reflexion "On a retrouvé une référence sur le côté du récipient. Elle correspond à une sortie validée par Sael. La fiche de la réserve n'indique pas pour qui elle l'a sorti."
    $ investigation_add("j26_trial_reference")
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
    scene bg_repos at adaptive_fullscreen with dissolve
    $ showGroup([("elen", "fatigue", 0.33), ("noam", "inquiet", 0.69)])
    noam raison "Elen, je voudrais juste vérifier l'heure à laquelle vous avez échangé vos chambres."
    elen fatigue "C'était avant de dormir. Tomas m'a envoyé un message pour me dire qu'il avait fermé ma porte."
    noam inquiet "Tu l'as encore ?"
    "Elle me montre la conversation. Le message précède de plusieurs heures l'accès technique enregistré par Kael."
    $ investigation_add("j26_trial_chronologie")
    elen triste "Tu peux arrêter de me demander de te montrer ses messages, après ça ?"
    noam fatigue "Oui. Pardon."
    $ hideGroup()
    $ current_period = "Soir"
    scene bg_conclave at adaptive_fullscreen with dissolve
    play music "music/bgm_tense_meeting.mp3" fadein 0.7
    call trial_intro(subtitle=_("JOUR [current_day]")) from _call_kdtomas_3
    $ showGroup([("julian", "fatigue", 0.07), ("elen", "triste", 0.155), ("iris", "fatigue", 0.24), ("noam", "inquiet", 0.325), ("ryn", "agace", 0.41), ("sael", "neutre", 0.495), ("nyra", "neutre", 0.58), ("kael", "calme", 0.665), ("lysa", "neutre", 0.75), ("elias", "fatigue", 0.835), ("mara", "fatigue", 0.92)])
    julian raison "On va rester ici jusqu'à ce qu'on ait pris une décision. Je veux pas qu'on retrouve quelqu'un d'autre demain matin."
    ryn colere "Et qui t'a nommé chef, toi ?"
    mara agace "Ryn, on peut commencer sans se foutre sur la gueule ?"
    elen triste "Est-ce qu'on peut juste savoir ce qui est arrivé à Tomas ?"
    "Julian baisse les yeux vers la chaise vide. Il avait préparé quelque chose sur sa tablette, mais il finit par la retourner."
    iris raison "Je vais vous dire ce qu'on sait. Pas ce qu'on imagine. Si quelqu'un voit une erreur, qu'il m'arrête."
    nyra raison "D'accord. On avance point par point."
    jump _26_0_1_1_0_1_PHASE1

# Durée cible : 2 à 3 minutes, selon le nombre de rotations du débat.
label _26_0_1_1_0_1_PHASE1:
    $ kd_tomas_trial_phase = 1
    iris raison "Au départ, je n'avais pas de cause de décès certaine. Ce matin, Sael non plus."
    sael raison "Il n'y avait pas de blessure évidente. J'ai trouvé le flacon en cherchant des médicaments."
    julian inquiet "Des somnifères. Un flacon vide. Après la soirée qu'il avait passée, vous y avez forcément pensé."
    elen colere "Arrête ! Tu crois que je lui ai donné ma chambre pour qu'il se tue ?"
    julian fatigue "J'ai pas dit ça, Elen."
    lysa raison "Alors évite de lui faire dire ce qu'il aurait fait. Il peut plus te répondre."
    $ close_up("elen")
    elen triste "Il voulait juste dormir. Je lui ai dit qu'il serait tranquille chez moi."
    iris raison "Il faut comparer ce que le flacon suggère avec les constatations réelles."
    call kd_tomas_round("kd_tomas_p1") from _call_kdtomas_v2_1
    if _return[0] == "success":
        noam raison "Le rapport ne permet pas de dire qu'il a pris ces médicaments. On peut pas partir de cette conclusion."
        elen inquiet "Alors... il a peut-être rien fait ?"
    else:
        iris fatigue "Non, Julian. On ne peut même pas affirmer qu'il a pris un comprimé."
        noam fatigue "Ouais, j'ai confondu deux choses."
    mara reflexion "Et le truc trouvé en maintenance ?"
    kael raison "On l'a isolé. Ce n'est pas une pièce prévue dans le réseau."
    iris raison "L'examen est compatible avec une intoxication. Le matériel découvert rend l'intervention d'une autre personne très probable."
    sael fatigue "Ce n'est plus seulement l'histoire du flacon."
    call reactions([("elen", "inquiet"), ("ryn", "agace"), ("julian", "surpris")]) from _call_kdtomas_v2_2
    elen inquiet "Donc quelqu'un lui a fait ça pendant qu'il dormait ?"
    iris fatigue "C'est l'hypothèse qu'il faut examiner maintenant."
    noam inquiet "Merde..."
    ryn raison "Bien. On cherche qui a pu s'approcher de lui."
    jump _26_0_1_1_0_1_PHASE2

# Durée cible : 2 à 3 minutes.
label _26_0_1_1_0_1_PHASE2:
    $ kd_tomas_trial_phase = 2
    julian reflexion "J'ai un problème. Elias a galéré à ouvrir cette foutue porte. Si quelqu'un est entré, comment il a fermé derrière lui ?"
    elias raison "Le mécanisme était engagé depuis l'intérieur. Je confirme."
    mara reflexion "On a peut-être une tablette qui peut ouvrir toutes les chambres."
    kael raison "Ça ne résout pas la question du verrou. Et rien n'indique qu'une personne soit entrée par la porte."
    ryn agace "Alors comment il est mort ?"
    lysa fatigue "Vous avez vu les photos qu'on vous a envoyées ?"
    noam raison "Il faut distinguer la chambre de l'endroit où on a trouvé le dispositif."
    call kd_tomas_round("kd_tomas_p2") from _call_kdtomas_v2_3
    if _return[0] == "success":
        noam raison "Le dispositif était dans le réseau, pas dans la chambre. Le verrou n'empêchait pas ce qui est arrivé à Tomas."
        kael neutre "C'est exactement le problème."
    else:
        kael raison "La porte et le réseau sont deux accès distincts. Il faut repartir de la photo."
        lysa fatigue "On s'embrouille pour rien depuis dix minutes."
    "Elias affiche la photographie sur sa tablette, puis celle de la chambre. Il attend que les autres aient terminé de regarder."
    elias raison "La plaque qu'on voyait depuis le lit n'est pas le dispositif qu'on a retrouvé plus loin. C'est deux choses différentes."
    julian raison "Donc on peut exclure l'idée que quelqu'un ait forcé la porte avant nous."
    kael reflexion "En l'état, on n'a aucun élément qui l'indique."
    sael inquiet "Attendez. Si quelqu'un a préparé ça pour cette chambre, il savait où Tomas dormait ?"
    $ punch_in()
    elen inquiet "Ou alors il voulait me tuer, moi."
    "Personne ne lui répond immédiatement. Je vois Lysa lui prendre le poignet."
    nyra raison "C'est justement ce qu'il faut vérifier. On ne va pas te dire que quelqu'un te visait sans preuve."
    jump _26_0_1_1_0_1_PHASE3

# Durée cible : 3 minutes. La chronologie ne suppose pas une heure de décès exacte.
label _26_0_1_1_0_1_PHASE3:
    $ kd_tomas_trial_phase = 3
    mara reflexion "Si j'avais voulu faire du mal à Elen, j'aurais cherché sa chambre. Je vois pas pourquoi ce serait plus compliqué que ça."
    elen triste "J'aurais dû rester dans ma chambre."
    ryn colere "Tu vas pas commencer à dire ça !"
    elen colere "Mais c'est moi qui lui ai dit de venir !"
    iris raison "Elen, regarde-moi. Tu lui as proposé un endroit pour dormir. Tu n'as pas posé ce dispositif."
    sael fatigue "Tu n'as pas à t'excuser."
    nyra raison "Il y a un relevé de Kael et un échange de messages. On pourrait au moins remettre les événements dans l'ordre."
    call kd_tomas_round("kd_tomas_p3") from _call_kdtomas_v2_4
    if _return[0] == "success":
        noam raison "Le seul accès enregistré cette nuit est postérieur au changement de chambre. On ne peut pas affirmer que le dispositif visait Elen."
        kael raison "Oui. Ça ne fixe pas à lui seul l'heure de pose, mais ça donne une piste."
    else:
        kael raison "Regardez les dates sur les messages et sur le relevé. L'accès enregistré est postérieur à l'échange."
        noam fatigue "Donc on n'a pas de raison suffisante pour retenir Elen comme seule cible."
    $ close_up("noam")
    noam reflexion "Attendez, je vais noter ce qu'on sait vraiment, dans l'ordre."
    menu:
        "Quel événement doit venir en premier dans notre reconstitution ?"
        "Tomas et Elen échangent leurs chambres.":
            $ kd_tomas_trial_reconstruction = True
            $ kd_tomas_trial_successes += 1
            noam raison "Le message d'Elen le confirme. C'est notre premier repère."
        "Kael retrouve le journal d'accès.":
            elias raison "Ça, c'est aujourd'hui. On cherche les événements de la veille."
            noam fatigue "Oui, pardon. D'abord le changement de chambre."
        "La découverte de Tomas.":
            lysa reflexion "Ça vient à la fin, Noam."
            noam fatigue "Ouais. Je reprends. D'abord le changement de chambre."
    menu:
        "Qu'est-ce que le relevé nous permet réellement d'ajouter ?"
        "Une ouverture de l'accès technique après l'échange.":
            $ kd_tomas_trial_successes += 1
            noam raison "Le journal indique une ouverture, pas le meurtre lui-même."
        "L'heure exacte à laquelle Tomas a été tué.":
            iris raison "Non. On n'a pas cette précision."
            noam fatigue "L'heure de l'ouverture, alors. Pas celle de la mort."
        "L'identité certaine du meurtrier.":
            kael raison "On connaît une autorisation utilisée, pas une personne."
            noam raison "C'est vrai. Une ouverture de l'accès technique."
    "J'inscris la découverte du corps en dernier. Entre les trois événements, je laisse les informations qui nous manquent."
    nyra raison "C'est mieux. On ne va pas remplir les trous avec des suppositions."
    elen reflexion "Je l'avais dit à Sael. Pour la chambre."
    sael neutre "Tu m'avais demandé si tu pouvais lui laisser tes médicaments. Je m'en souviens."
    mara reflexion "À qui d'autre ?"
    elen fatigue "Je sais plus. On était dans le couloir, y avait des gens qui passaient."
    nyra raison "Alors on ne prétend pas que Sael était la seule. Mais on sait qu'elle était au courant."
    ryn agace "Et ça veut dire quoi, ça ?"
    nyra neutre "Exactement ce que j'ai dit."
    jump _26_0_1_1_0_1_PHASE4

# Durée cible : 3 à 4 minutes.
label _26_0_1_1_0_1_PHASE4:
    $ kd_tomas_trial_phase = 4
    if j26_alt_julian:
        noam raison "Julian, quand on a parlé cet après-midi, tu m'as dit que t'avais traîné un peu avant de rentrer. Tu peux être plus précis maintenant ?"
        julian fatigue "J'ai pas vraiment envie de recommencer."
    julian raison "Bon, qui a été vu dans les dortoirs ?"
    lysa blase "Tu veux commencer par toi ?"
    julian agace "Quoi, moi ?"
    mara raison "On était ensemble avec Ryn. Ensuite, tu t'es barré. Tu nous as pas dit où tu allais."
    ryn reflexion "Je suis rentré après. J'ai pas suivi Julian."
    $ investigation_add("j26_trial_temoins")
    julian fatigue "J'étais en colère. Ça ne fait pas de moi un meurtrier."
    elen inquiet "Il y a quelqu'un qui a frappé à la porte de Tomas très fort avant qu'on échange."
    julian reflexion "..."
    noam inquiet "Julian ?"
    julian agace "Je vous ai dit que j'étais avec les autres !"
    call kd_tomas_round("kd_tomas_p4") from _call_kdtomas_v2_5
    if _return[0] == "success":
        noam raison "Pas toute la soirée. Mara et Ryn t'ont vu partir. Tu faisais quoi après ?"
    else:
        mara agace "On vient de te dire qu'on t'avait pas suivi. Arrête de répondre à notre place."
        noam reflexion "Julian, tu es allé où ?"
    call cutin("julian") from _call_kdtomas_v2_6
    julian colere "D'accord, c'était moi !"
    elen surpris "Quoi ?"
    julian fatigue "Les coups à sa porte. Je voulais qu'il m'explique son vote. Il a pas ouvert."
    ryn colere "T'es vraiment un connard."
    julian colere "Tu veux que je te rappelle ce que tu lui as dit hier ?"
    mara agace "Tous les deux, fermez-la."
    "Elen se lève à moitié. Julian tend la main vers elle et se ravise."
    elen colere "Il avait peur de rentrer chez lui à cause de toi !"
    julian triste "Je sais. J'aurais dû le laisser tranquille."
    iris raison "Julian, as-tu vu Tomas ensuite ?"
    julian fatigue "Non. Je vous jure que non. Je suis rentré."
    noam raison "Quand Elen a entendu les coups, Tomas n'avait pas encore changé de chambre."
    kael raison "Et aucune trace ne relie Julian à l'accès technique pour l'instant."
    nyra raison "Il a menti sur ses déplacements. C'est grave. Mais ce mensonge explique les coups, pas le dispositif."
    lysa reflexion "Et ton badge à toi, Nyra ? On en parle quand ?"
    call reactions([("nyra", "neutre"), ("sael", "reflexion"), ("elias", "inquiet")]) from _call_kdtomas_v2_7
    kael raison "Le journal porte son autorisation. C'est tout ce que je peux confirmer à partir du relevé initial."
    nyra raison "J'ai laissé mon badge près du pupitre dans la salle d'observation avant de rentrer. Je l'ai récupéré le matin."
    noam inquiet "Et tu ne l'as pas remarqué en rentrant ?"
    nyra neutre "La chambre était accessible avec ma tablette. Je ne l'ai pas cherché."
    elias raison "Le lecteur ne vérifie pas le visage du porteur. Si quelqu'un avait trouvé le badge, il aurait pu s'en servir."
    ryn agace "Donc on oublie Nyra et on continue à regarder Sael ?"
    nyra raison "Non. Si vous avez autre chose contre moi, présentez-le. Mais ne transformez pas ce relevé en vidéo."
    "Kael fait défiler le journal qu'il a extrait cet après-midi. Il n'a pas de donnée supplémentaire à nous présenter à cet instant."
    jump _26_0_1_1_0_1_PHASE5

# Durée cible : 3 minutes.
label _26_0_1_1_0_1_PHASE5:
    $ kd_tomas_trial_phase = 5
    iris raison "Les résidus sont compatibles avec un échantillon de Bulbuma. Il existe plusieurs origines possibles."
    ryn colere "Et voilà. On en revient toujours à Limen."
    sael raison "Ryn, laisse-la finir."
    mara reflexion "On n'a pas apporté toutes nos affaires personnelles, si ? Il faudrait déjà savoir comment ce produit est arrivé ici."
    ryn agace "On a pas trimballé ça dans nos valises !"
    kael raison "Le registre de livraison peut nous aider."
    call kd_tomas_round("kd_tomas_p5") from _call_kdtomas_v2_8
    if _return[0] == "success":
        noam raison "Le registre mentionne des échantillons déjà présents dans le stock du Conclave. L'origine géographique ne nous donne aucun nom."
        ryn neutre "Merci. Enfin."
    else:
        iris fatigue "Non, Ryn. Il y en avait au Conclave. Ce n'est pas une preuve contre ton district."
        ryn agace "J'avais bien compris que vous alliez nous regarder de travers."
    elias reflexion "Il y a autre chose. La référence sur le côté du récipient correspond à une sortie de la réserve."
    julian raison "Qui l'a sorti ?"
    elias raison "La fiche qu'on a consultée porte la signature de Sael."
    "Sael se redresse immédiatement."
    sael colere "J'ai validé un retrait. Je fais ça tout le temps !"
    iris reflexion "Je peux confirmer que c'est elle qui s'occupe souvent des stocks."
    mara raison "Mais le récipient qu'on retrouve dans la maintenance, c'est précisément celui-là ?"
    kael raison "La référence correspond."
    call reactions([("elen", "inquiet"), ("ryn", "surpris"), ("sael", "colere")]) from _call_kdtomas_v2_9
    ryn colere "Vous êtes en train de dire quoi ? Qu'elle a signé un papier pour tuer quelqu'un ?"
    nyra raison "Personne n'a dit ça. Sael, à qui était destiné le matériel ?"
    sael fatigue "Je ne sais plus. J'ai fait plusieurs retraits. J'ai validé des demandes, laissé des affaires de côté..."
    elias reflexion "L'aperçu du registre ne donne que le nom de la personne qui a validé."
    noam inquiet "Donc tu l'as peut-être donné à quelqu'un ?"
    sael raison "Oui ! Bien sûr !"
    julian agace "Et ce quelqu'un, tu peux nous donner son nom ?"
    sael fatigue "Pas sans le document complet, non."
    nyra neutre "D'accord. Mais on ne peut pas écarter la signature sous prétexte qu'une remise est possible."
    "Je regarde les deux fiches côte à côte. Le même numéro apparaît sur chacune. Ce n'est plus simplement une question d'origine botanique."
    jump _26_0_1_1_0_1_PHASE6

# Durée cible : 4 minutes. La mauvaise piste a un mobile plausible mais non exclusif.
label _26_0_1_1_0_1_PHASE6:
    $ kd_tomas_trial_phase = 6
    if j26_alt_elen:
        noam reflexion "Elen, cet après-midi tu m'as dit que des gens passaient dans le couloir. On ne peut pas exclure qu'ils vous aient entendus."
        elen fatigue "Oui. Je suis sûre qu'on n'était pas seuls."
    elen inquiet "Mais pourquoi Sael aurait fait ça ?"
    "Sael se tourne vers elle. Pendant une seconde, elle a l'air de ne pas savoir si elle doit la remercier."
    sael fatigue "Je n'avais aucune raison de lui faire du mal."
    nyra raison "Tu lui avais parlé hier soir ?"
    sael neutre "Oui. Je lui ai proposé de venir à l'infirmerie. Il n'allait pas bien."
    ryn inquiet "Sael..."
    sael reflexion "Quoi ?"
    ryn fatigue "Laisse tomber."
    julian raison "Non, attends. Qu'est-ce qu'il y a ?"
    ryn colere "Ça te regarde pas."
    iris agace "Ryn, on ne peut pas choisir les informations qu'on garde en fonction de la personne qu'elles concernent."
    "Ryn regarde Sael. Elle détourne le regard la première."
    ryn fatigue "Je l'ai entendue lui parler du vote. Elle lui a dit qu'il fallait qu'il revienne sur sa décision. Après l'annonce des morts, elle était furieuse."
    $ investigation_add("j26_trial_dispute")
    sael colere "Je lui ai demandé de réfléchir aux conséquences, pas de se laisser faire !"
    nyra raison "Tu viens de dire que vous aviez parlé de sa santé."
    call kd_tomas_round("kd_tomas_p6") from _call_kdtomas_v2_10
    if _return[0] == "success":
        noam raison "Ryn a entendu une discussion politique. Sael, pourquoi tu nous l'as pas dit ?"
    else:
        ryn fatigue "C'était pas juste une histoire d'infirmerie. Arrête de faire comme si j'avais pas entendu."
        noam inquiet "Sael, explique-nous."
    $ close_up("sael")
    sael colere "Parce que je lui ai dit des choses que je regrette ! Ça vous suffit ?"
    elen triste "Qu'est-ce que tu lui as dit ?"
    sael fatigue "Que des gens étaient morts. Qu'il pouvait pas continuer comme si de rien n'était. Je lui ai dit que c'était aussi sa responsabilité."
    "Sael baisse la tête. Elen a les yeux pleins de larmes."
    sael triste "Je voulais qu'il revienne au vote. C'est tout. Je l'ai pas tué."
    call reactions([("elen", "triste"), ("ryn", "inquiet"), ("julian", "fatigue")]) from _call_kdtomas_v2_11
    julian fatigue "On lui a tous reproché quelque chose."
    mara raison "Oui, sauf qu'on n'a pas tous notre signature sur le registre."
    ryn colere "Mara !"
    nyra raison "Sael connaissait la chambre. Elle connaissait le produit. Elle avait accès au matériel. Et il manque une partie de son alibi."
    sael colere "Mais vous avez la même absence d'alibi pour la moitié des gens ici !"
    iris raison "C'est vrai. Et on n'a pas la preuve que c'est elle qui s'est servie du récipient."
    elias reflexion "Il faudrait récupérer le détail de la sortie. La console n'affichait qu'un résumé."
    julian agace "Et pendant qu'on attend, on laisse tout le monde se balader ?"
    noam raison "Non. Mais on doit comprendre ce que nos preuves veulent dire."
    if kd_tomas_trial_successes >= 6:
        lysa raison "Écoutez-le deux secondes. Il a passé la journée à vérifier ce qu'on raconte."
        "Julian acquiesce à contrecœur. Plusieurs personnes se tournent vers moi."
    elif kd_tomas_trial_successes >= 3:
        lysa fatigue "On peut au moins finir de comparer les relevés."
        julian raison "D'accord. Après, il faut décider."
    else:
        mara agace "On a déjà perdu assez de temps à revenir sur les mêmes trucs."
        iris raison "Ce n'est pas une raison pour sauter la dernière vérification."
    jump _26_0_1_1_0_1_PHASE7

# Durée cible : 2 à 4 minutes. Deux associations valides dans le même débat.
# La route secrète n'est pas un bouton, une minuterie ou une condition de score.
label _26_0_1_1_0_1_PHASE7:
    $ kd_tomas_trial_phase = 7
    julian raison "On récapitule et on décide ce qu'on fait jusqu'au départ. Rien de définitif."
    ryn colere "Je refuse que vous enfermiez Sael alors que c'est le badge de Nyra qui apparaît."
    kael raison "On sait seulement quelle autorisation a été utilisée. On ne peut pas identifier son porteur avec ce relevé."
    nyra raison "Le repère blanc ne change rien à la provenance du récipient. La question, c'est qui avait le matériel et quand."
    iris fatigue "Et même sur le matériel, le registre n'identifie pas l'utilisateur."
    "Je relis une dernière fois les pièces du dossier."
    call kd_tomas_round("kd_tomas_p7") from _call_kdtomas_v2_12
    if _return[0] == "success" and _return[1] == "annexe":
        jump _26_0_1_1_0_1_SECRET_CONFRONTATION
    if _return[0] == "success":
        noam raison "Le badge ne disculpe pas Sael à lui seul. On ne sait pas qui l'avait."
        ryn colere "Alors tu vas vraiment laisser faire ça ?"
    else:
        iris raison "Le badge ne permet ni de condamner Nyra ni de disculper Sael."
        "Ryn secoue la tête. Je ne trouve pas de nouvel argument."
    nyra raison "On a une décision de sûreté à prendre, pas un jugement définitif."
    $ wide_shot()
    "Je remets les pièces du dossier côte à côte. Je voudrais être sûr de ne pas confondre ce qu'on sait avec ce qu'on en déduit."
    menu:
        "Quel élément relie concrètement Sael au matériel retrouvé ?"
        "La référence du récipient et la sortie enregistrée sous sa signature.":
            $ kd_tomas_trial_successes += 1
            noam raison "C'est la référence qui correspond au registre. Pas seulement l'origine du produit."
        "La provenance géographique de la plante.":
            iris raison "Non. Les échantillons étaient déjà ici, on l'a établi."
            noam fatigue "Oui. C'est la référence du récipient qu'il faut retenir."
        "Le flacon retrouvé près du corps.":
            lysa reflexion "Le flacon n'a rien à voir avec le matériel trouvé en maintenance."
            noam fatigue "Tu as raison. Il faut relire le registre."
    menu:
        "Qu'est-ce que cette signature permet réellement d'établir ?"
        "Sael a validé le retrait ; on ignore encore qui a utilisé le matériel.":
            $ kd_tomas_trial_successes += 1
            noam raison "On a une sortie de stock, pas un constat de meurtre."
            iris raison "C'est exactement ce que je veux voir dans le compte rendu."
        "Sael est la seule personne qui ait pu utiliser le matériel.":
            kael raison "Le registre ne permet pas de dire ça. Quelqu'un d'autre a pu le recevoir."
            noam fatigue "D'accord. Je vais corriger."
        "La signature disculpe automatiquement tous les autres représentants.":
            lysa agace "Non, Noam. On n'en est pas là."
            noam fatigue "Oui. Pardon."
    "Je laisse une case vide à côté de la ligne qui devrait identifier le porteur du badge. Je ne trouve pas d'autre élément à y ajouter."
    jump _26_0_1_1_0_1_VERDICT_SAEL

# CONTRE-ENQUÊTE — 4 réfutations additionnelles. Aucun indice sur les Éidons.
label _26_0_1_1_0_1_SECRET_CONFRONTATION:
    $ kd_tomas_hidden_successes = 0
    call cutin("noam") from _call_kdtomas_v2_13
    noam reflexion "Attends, Nyra. Comment tu sais que le repère était blanc ?"
    nyra reflexion "Quoi ?"
    noam raison "Kael l'a vu sous le récipient. C'est pas dans la photo qu'on vous a montrée."
    kael surpris "C'est vrai. J'ai gardé ce détail dans l'annexe."
    nyra neutre "Tu as dû le mentionner quand tu présentais les photos."
    iris raison "Non. Il me l'a envoyé à part."
    "Nyra regarde le document que Kael vient d'afficher. Elle ne paraît pas particulièrement inquiète."
    nyra raison "Très bien. Je peux me tromper sur le moment où j'ai entendu quelque chose. Ça ne signifie pas que j'ai tué Tomas."
    call kd_tomas_secret_round("kd_tomas_s1") from _call_kdtomas_v2_14
    if _return[0] == "success":
        noam raison "Le rapport transmis au groupe n'en parle pas. Les seuls qui ont vu la face inférieure, c'est nous."
    else:
        lysa inquiet "J'étais là. Il n'a envoyé que la photo du dessus. Le détail est resté entre nous."
    sael reflexion "Moi, j'ai reçu le rapport public. Je n'avais jamais entendu parler de cette marque."
    call reactions([("sael", "inquiet"), ("elen", "surpris"), ("julian", "reflexion")]) from _call_kdtomas_v2_15
    nyra raison "Je comprends votre question. Mais vous n'avez pas établi comment j'ai eu cette information."
    noam raison "Alors reprenons le reste. Ton badge a ouvert un accès à deux heures dix-sept."
    nyra neutre "Ce n'est toujours pas moi que le lecteur identifie."
    elias reflexion "Attends. Le relevé qu'on a sorti tout à l'heure est un résumé."
    kael raison "Tu peux récupérer l'historique détaillé d'ici ?"
    elias raison "Je vais essayer."
    "Il se penche sur la console. Nyra attend. Je vois Sael regarder par-dessus l'épaule d'Elias."
    elias surpris "Il y a une validation séparée sur la session personnelle de Nyra, juste après l'ouverture."
    $ investigation_add("j26_trial_session")
    nyra raison "Vous ne savez pas qui a pu accéder à cette session."
    kael raison "Le second relevé est indépendant du badge. Il faut expliquer les deux."
    call kd_tomas_secret_round("kd_tomas_s2") from _call_kdtomas_v2_16
    if _return[0] == "success":
        noam raison "Tu nous as dit qu'il suffisait que quelqu'un prenne ton badge. Le journal montre que ce n'est pas la seule autorisation."
    else:
        elias raison "Le prêt du badge n'explique pas l'autre validation. C'est bien ce que je vous montre."
    nyra raison "Je ne conteste pas le document. Je conteste votre interprétation."
    julian agace "Alors quelle est la tienne ?"
    nyra neutre "Même si j'étais passée par cet accès, ça ne prouve pas que j'ai touché le récipient."
    $ close_up("sael")
    sael raison "Elias, tu viens de retrouver un historique complet. Tu peux faire pareil pour le registre de matériel ?"
    elias raison "Oui. Donne-moi la référence."
    "Sael lui montre la fiche. Il ouvre la demande originale et fait défiler la page."
    elias reflexion "Il y a bien deux champs. La personne qui valide... et la personne qui reçoit."
    "Il s'arrête sur le second nom. Je me penche au-dessus de la table."
    elias surpris "Nyra."
    $ investigation_add("j26_trial_cession")
    ryn colere "Putain..."
    call kd_tomas_secret_round("kd_tomas_s3") from _call_kdtomas_v2_17
    if _return[0] == "success":
        noam raison "Sael a validé la sortie. Toi, tu as confirmé la réception du même récipient."
    else:
        sael raison "C'est ta demande, Nyra. Ma signature est sur la première ligne, la tienne sur la seconde."
    nyra raison "J'ai emprunté du matériel pour la salle d'observation. C'était autorisé."
    mara agace "Et tu comptais nous le dire quand ? Après qu'on l'ait enfermée ?"
    nyra neutre "Je n'avais pas mémorisé une référence de stock."
    ryn colere "T'as une réponse pour tout !"
    iris raison "Ryn, laisse-la parler. On veut comprendre pourquoi elle l'avait."
    nyra raison "Je peux l'avoir reçu sans l'avoir utilisé. Quelqu'un d'autre a pu le récupérer."
    noam inquiet "Il aurait pris ton badge, accédé à ta session et récupéré le récipient que tu avais emprunté ?"
    nyra raison "Je dis que chacun de ces éléments a ses limites."
    lysa agace "Et le détail que tu connaissais sans l'avoir vu, il fait partie des limites aussi ?"
    call reactions([("julian", "agace"), ("iris", "inquiet"), ("elen", "triste")]) from _call_kdtomas_v2_18
    "Nyra pose sa tablette sur la table. Pour la première fois, elle prend le temps de réfléchir avant de répondre."
    jump _26_0_1_1_0_1_SECRET_MOBILE

# Durée cible : 3 à 4 minutes.
label _26_0_1_1_0_1_SECRET_MOBILE:
    noam raison "Tomas avait trouvé quelque chose hier. Un appareil près du pupitre. Il voulait le montrer à Kael."
    kael reflexion "Il ne m'en a jamais parlé."
    nyra raison "J'ai vu Tomas travailler comme vous tous. Je ne sais pas de quel appareil tu parles."
    noam reflexion "Il avait sa tablette avec lui. On peut vérifier s'il avait noté quelque chose ?"
    iris raison "Elle est dans les affaires qu'on a conservées. Kael, tu peux consulter les documents locaux sans modifier les originaux ?"
    kael neutre "Oui."
    "Iris récupère la tablette de Tomas. Kael ouvre les brouillons locaux en présence des autres."
    kael reflexion "Il avait préparé un message pour moi. Il voulait faire vérifier un appareil et un signal."
    elias raison "Il a aussi une conversation avec Nyra à propos de ça."
    "Le dernier message de Nyra lui demande de ne pas transmettre ses observations avant qu'ils aient pu en parler."
    $ investigation_add("j26_trial_message")
    nyra raison "Il me posait beaucoup de questions. Je lui avais proposé de vérifier avant d'alerter tout le monde."
    noam inquiet "Tu viens de nous dire que tu savais pas de quel appareil je parlais."
    call kd_tomas_secret_round("kd_tomas_s4") from _call_kdtomas_v2_19
    if _return[0] == "success":
        noam raison "Il t'en a parlé. Tu lui as répondu. Et tu savais qu'il voulait demander de l'aide à Kael."
    else:
        kael raison "Le message est clair, Nyra. Vous avez parlé de l'appareil. Il n'y a pas d'ambiguïté là-dessus."
    elen inquiet "Pourquoi ?"
    nyra neutre "Elen..."
    call cutin("elen") from _call_kdtomas_v2_20
    elen colere "Non ! Pourquoi tu lui as demandé de pas en parler ?!"
    "Nyra inspire. Elle regarde brièvement Kael, puis Noam."
    nyra raison "L'appareil était à moi."
    julian surpris "Quoi ?"
    noam raison "Pourquoi tu voulais le récupérer ?"
    nyra neutre "Ça ne vous concerne pas."
    ryn colere "Tomas est mort et ça nous concerne pas ?!"
    iris agace "Réponds, Nyra."
    "Elle se tait. Je vois Elen s'accrocher au bord de la table."
    $ wide_shot()
    "Je reprends le dossier depuis le début. Cette fois, la fiche complète du stock est posée à côté du rapport de Kael."
    menu:
        "Quel élément détruit la principale preuve matérielle contre Sael ?"
        "La fiche de remise du récipient à Nyra.":
            $ kd_tomas_hidden_successes += 1
            noam raison "Sael avait validé la sortie. C'est toi qui as confirmé la réception du matériel."
        "La provenance du Bulbuma.":
            sael raison "Ce n'est pas ça qui m'innocente. C'est le destinataire de la demande."
            noam raison "Oui. La fiche de remise."
        "Le flacon d'Elen.":
            iris raison "On parle du matériel, Noam. Regarde les deux signatures."
            noam raison "La fiche de remise. D'accord."
    menu:
        "Quel élément explique pourquoi Tomas représentait une menace pour Nyra ?"
        "Son message et le brouillon destiné à Kael.":
            $ kd_tomas_hidden_successes += 1
            noam raison "Il avait trouvé ton appareil et il voulait le faire examiner. Tu le savais."
        "Les manifestations après le vote.":
            julian fatigue "Ça, ça nous concernait tous. On cherche pourquoi Nyra, précisément."
            noam raison "C'est le message sur l'appareil."
        "La seule ouverture de l'accès technique.":
            kael raison "Ça ne nous dit rien sur ses raisons. Relis le message de Tomas."
            noam raison "Il voulait faire examiner l'appareil."
    noam raison "On a le matériel que tu as reçu, les deux validations, le détail que personne ne t'a communiqué et le message de Tomas."
    noam inquiet "Il avait trouvé quelque chose que tu voulais garder secret."
    nyra raison "Oui."
    elen triste "Et alors ? Tu pouvais lui demander de se taire !"
    nyra fatigue "Je sais."
    $ close_up("nyra")
    nyra neutre "C'est moi qui l'ai tué."
    pause 0.7
    call reactions([("elen", "surpris"), ("sael", "colere"), ("ryn", "colere"), ("iris", "inquiet")]) from _call_kdtomas_v2_21
    elen colere "Tu m'as aidée à chercher qui l'avait tué ! Tu étais là quand j'arrivais plus à parler !"
    "Elen se lève brutalement. Lysa la retient avant qu'elle arrive à hauteur de Nyra."
    lysa inquiet "Elen, attends !"
    elen colere "Lâche-moi !"
    sael colere "Et tu allais me laisser prendre sa place ?"
    nyra fatigue "Oui."
    ryn colere "Je vais te..."
    iris colere "RYN, ASSIEDS-TOI !"
    "Kael se place entre eux. Julian se lève à son tour."
    julian raison "On arrête. Personne ne la touche. On a les documents et son aveu."
    noam inquiet "Pourquoi, Nyra ? Qu'est-ce qu'il y avait dans cet appareil ?"
    nyra raison "Je ne vous donnerai pas cette information."
    noam colere "Tu viens de nous dire que t'as tué Tomas !"
    nyra fatigue "Et je ne changerai pas ma réponse."
    "Elen pleure derrière Lysa. Je n'arrive plus à la regarder."
    $ kd_tomas_secret = True
    call _26_0_1_1_0_1_VERDICT_NYRA_DISCOVERED from _call_kdtomas_v2_22
    $ kd_tomas_verdict = "nyra"
    $ j29a_nyra_detained = True
    $ j29a_accuse = "nyra"
    $ j29a_contradiction = True
    julian raison "On conserve les preuves. Nyra restera sous surveillance jusqu'au retour."
    sael fatigue "On ne va pas lui refuser de manger ni la laisser seule avec Ryn."
    nyra neutre "Très bien."
    if kd_tomas_hidden_successes >= 5:
        lysa raison "Noam... Heureusement que tu l'as arrêtée."
    else:
        lysa fatigue "On a failli enfermer Sael. Putain, on a vraiment failli le faire."
    jump _26_0_1_1_0_1_TRIAL_CLOSE

# Durée cible : 2 minutes. Le verdict est une détention provisoire, pas une peine.
label _26_0_1_1_0_1_VERDICT_SAEL:
    julian raison "Sael, tu connaissais le produit et le changement de chambre. Le matériel est sorti sous ta signature. Et tu nous as caché votre dispute."
    sael colere "Parce que j'avais honte de ce que je lui avais dit ! C'est pas pareil !"
    ryn colere "Noam, dis-leur quelque chose !"
    if j26_alt_ryn:
        ryn agace "T'es venu me voir cet après-midi. Je t'ai répondu à tout !"
    if kd_tomas_trial_successes >= 8:
        noam inquiet "J'ai vérifié les documents. Le badge reste une piste, mais le reste concorde beaucoup trop pour qu'on ignore Sael."
        ryn colere "Donc toi aussi ?"
    elif kd_tomas_trial_successes >= 3:
        noam fatigue "Je suis pas sûr à cent pour cent. Mais pour l'instant je trouve pas d'autre explication qui rassemble autant de faits."
        ryn colere "T'as besoin d'une explication ou de la bonne personne ?!"
    else:
        noam fatigue "Je sais plus quoi penser. Je trouve rien pour expliquer les relevés autrement."
        ryn colere "Alors arrête de parler comme si vous aviez résolu le meurtre !"
    iris raison "Il faut le dire clairement : on n'a pas de preuve définitive contre elle."
    mara agace "Et si on laisse passer quelqu'un qui a tué Tomas, on fait quoi ?"
    sael colere "Je suis encore dans cette salle, Mara !"
    call reactions([("sael", "colere"), ("ryn", "colere"), ("elen", "inquiet")]) from _call_kdtomas_v2_23
    nyra raison "On ne prononce pas une peine. On décide de la garder sous surveillance jusqu'au retour. Les autorités auront les dossiers."
    kael fatigue "Je peux sécuriser sa chambre. Quelqu'un doit rester dans le couloir."
    elias inquiet "Et si elle est innocente ?"
    julian raison "On la libérera dès qu'on aura de quoi remettre la décision en cause."
    ryn colere "Vous allez pas la toucher !"
    sael fatigue "Ryn. Arrête."
    "Il se tourne vers elle, bouche ouverte."
    sael raison "Si tu te bats avec eux, ils vont aussi t'enfermer. J'ai pas envie que ça arrive."
    elen triste "Je veux juste que ça s'arrête..."
    sael fatigue "D'accord. Je vais y aller. Mais quand vous vous rendrez compte de votre erreur, ne venez pas me dire que vous n'aviez pas le choix."
    "Je baisse les yeux. Nyra demande à Kael d'accompagner Sael. Iris insiste pour qu'elle puisse lui parler à tout moment."
    $ kd_tomas_verdict = "sael"
    $ kd_tomas_secret = False
    $ j29a_contradiction = False
    $ j29a_accuse = "sael"
    $ j29a_nyra_detained = False
    jump _26_0_1_1_0_1_TRIAL_CLOSE

# Une erreur de gameplay n'annule pas une information déjà établie.
# Les aides des autres représentants modulent la responsabilité de Noam.
label kd_tomas_round(refutation_id):
    call refutation_run(refutation_id) from _call_kdtomas_v2_24
    $ _kd_tomas_result = _return
    if _kd_tomas_result[0] == "success":
        $ kd_tomas_trial_successes += 1
        call play_noam_interupt from _call_kdtomas_v2_25
    return _kd_tomas_result

label kd_tomas_secret_round(refutation_id):
    call refutation_run(refutation_id) from _call_kdtomas_v2_26
    $ _kd_tomas_result = _return
    if _kd_tomas_result[0] == "success":
        $ kd_tomas_hidden_successes += 1
        call play_noam_interupt from _call_kdtomas_v2_27
    return _kd_tomas_result

label _26_0_1_1_0_1_TRIAL_CLOSE:
    $ kd_tomas_trial_done = True
    $ kd_tomas_trial_phase = 7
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
