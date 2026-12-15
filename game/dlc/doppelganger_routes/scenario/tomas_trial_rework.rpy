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
default kd_tomas_crisis_checked = []
default kd_tomas_search_seen = []
default kd_tomas_search_room = ""
default kd_tomas_pressure = 1
default kd_tomas_b_reopened = False
default kd_tomas_all_evacuated = False
default kd_tomas_j28_message_sent = False
default kd_tomas_transport = ""
default kd_tomas_trial_successes = 0
default kd_tomas_trial_phase = 0
default kd_tomas_trial_reconstruction = False
default kd_tomas_hidden_successes = 0

# Variables historiques conservées pour les sauvegardes et la roadmap.
default j27a_yanma = False
default j27a_eid = False
default j27a_notes = False
default j27a_chambre = False
default j27a_iris = False
default j27a_kael = False
default j27a_sael = False
default j27a_appareil_absent = False
default j28a_plaque = False
default j28a_bol = False
default j28a_bulbuma = False
default j28a_detours = 0
default j28a_air_traced = False
default j29a_reconstitution = 0
default j29a_erreurs = 0
default j29a_mobile = ""
default j29a_badge_nyra = False
default j29a_signal = False
default j29a_objections = 0
default j29a_accuse = ""
default j29a_contradiction = False
default j29a_nyra_detained = False
default j30a_pirate_reveal = False
default j30a_tomas_truth = False
default j30a_nyra_escaped = False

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
            ("julian", "determine", _("Le verrou était engagé. [[Le meurtrier devait entrer dans la chambre]].")),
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
            ("julian", "determine", _("On doit décider [[qui garder sous surveillance]].")),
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
        "j29_trial_relecture": {"category": "preuves", "title": "LA CONTRADICTION OUBLIÉE", "desc": "La personne qui se présentait comme Nyra a évoqué le repère blanc du récipient avant que ce détail soit communiqué au groupe. Cela remet en cause sa déposition et le verdict contre Sael.", "day": "J29", "origin": "PROCÈS DE TOMAS", "status": "CONFIRMÉ", "manual_only": True},
        "j29_trial_cession": {"category": "preuves", "title": "FICHE DE REMISE RÉEXAMINÉE", "desc": "La demande originale distingue la validation de la sortie par Sael et la réception du récipient par la personne identifiée comme Nyra. Le registre ne prouve pas à lui seul l\'identité du meurtrier.", "day": "J29", "origin": "ARCHIVE LOCALE", "status": "CONFIRMÉ", "manual_only": True},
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

# Aucun nouvel asset : tous les panneaux sont dessinés avec les composants Ren'Py.
# Écran appelé uniquement par call screen ; les contrôles ne sont pas chronométrés.
screen kd_tomas_emergency_map(checked=()):
    modal True
    zorder 220
    $ checked_count = len(checked)
    frame:
        xalign 0.5
        yalign 0.47
        xsize 1180
        padding (38, 28)
        background Solid("#101a28f5")
        vbox:
            spacing 18
            hbox:
                spacing 24
                text _("CONCLAVE / ÉTAT DE CRISE") color "#ff9298" size 34
                text _("GROUPES VÉRIFIÉS : [checked_count] / 3") color "#b7d8ed" size 24 yalign 0.5
            add Solid("#40566a") xsize 1104 ysize 2
            text _("OBSERVATION : liaison coupée     •     MAINTENANCE : secteur isolé") color "#ff969e" size 24
            text _("Les représentants sont dispersés. Retrouver les groupes avant de rejoindre les dortoirs.") color "#e8edf5" size 27
            for key, title, detail in [("medical", _("INFIRMERIE"), _("Iris et Elen — aide demandée")), ("common", _("SALLE DE REPOS"), _("Ryn et Sael — dernier contact")), ("cafeteria", _("CAFÉTÉRIA"), _("Lysa, Mara et Elias — liaison intermittente"))]:
                button:
                    xfill True
                    padding (20, 14)
                    background Solid("#1e3041" if key not in checked else "#18342e")
                    hover_background Solid("#314c64")
                    sensitive key not in checked
                    action Return(key)
                    vbox:
                        spacing 4
                        text title color ("#a5e0c3" if key in checked else "#d2e7f7") size 27
                        text (_("Groupe localisé — évacuation engagée") if key in checked else detail) color "#bed0dd" size 23
            textbutton _("Rejoindre les dortoirs"):
                xalign 1.0
                sensitive len(checked) == 3
                action Return("dorms")
            text _("Les secteurs isolés ne peuvent pas être explorés.") color "#a6bbc9" size 21

# Pulsation lente et sans alternance de flashs blancs ; aucun alpha sur les sprites.
transform kd_tomas_alarm_pulse:
    alpha 0.055
    ease 1.1 alpha 0.18
    ease 1.1 alpha 0.055
    repeat

transform kd_tomas_alarm_critical_pulse:
    alpha 0.08
    ease 0.85 alpha 0.27
    ease 0.85 alpha 0.08
    repeat

screen kd_tomas_alarm_overlay():
    zorder 15
    if kd_tomas_pressure >= 3:
        add Solid("#a31c2d") at kd_tomas_alarm_critical_pulse
    else:
        add Solid("#a31c2d") at kd_tomas_alarm_pulse
    frame:
        xalign 0.5
        ypos 24
        padding (16, 8)
        background Solid("#260e19dd")
        if kd_tomas_pressure >= 3:
            text _("ALERTE MAXIMALE • ÉVACUATION") size 24 color "#ffc7c7"
        else:
            text _("ALERTE • PRESSION INSTABLE") size 24 color "#ffc7c7"

screen kd_tomas_search_hint():
    zorder 210
    $ search_count = len(kd_tomas_search_seen)
    frame:
        xpos 24
        ypos 110
        padding (18, 12)
        background Solid("#101c29de")
        vbox:
            spacing 4
            text _("Retrouver Nyra") color "#b9d9ee" size 24
            text _("Observation, archives, infirmerie") size 20 color "#edf4fa"
            text _("[search_count] / 3 lieux vérifiés") size 19 color "#a8becd"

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
    play music audio.music_mystery_02 fadein 0.6 fadeout 0.7 volume 1.0 if_changed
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
    $ trial_session_resume([a for a in KDTS_RING[:12] if a != "tomas"])
    play music kd_ost("music_refutation", "music_politics") fadein 0.7 fadeout 0.7 volume 1.0 if_changed
    call trial_intro(subtitle=_("JOUR [current_day]"), stage=False) from _call_kdtomas_3
    $ trial_session_group([("julian", "fatigue", 0.07), ("elen", "triste", 0.155), ("iris", "fatigue", 0.24), ("noam", "inquiet", 0.325), ("ryn", "agace", 0.41), ("sael", "neutre", 0.495), ("nyra", "neutre", 0.58), ("kael", "calme", 0.665), ("lysa", "neutre", 0.75), ("elias", "fatigue", 0.835), ("mara", "fatigue", 0.92)])
    julian determine "On va rester ici jusqu'à ce qu'on ait pris une décision. Je veux pas qu'on retrouve quelqu'un d'autre demain matin."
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
    julian determine "Donc on peut exclure l'idée que quelqu'un ait forcé la porte avant nous."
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
    julian determine "Bon, qui a été vu dans les dortoirs ?"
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
    julian determine "Qui l'a sorti ?"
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
    julian determine "Non, attends. Qu'est-ce qu'il y a ?"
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
        julian determine "D'accord. Après, il faut décider."
    else:
        mara agace "On a déjà perdu assez de temps à revenir sur les mêmes trucs."
        iris raison "Ce n'est pas une raison pour sauter la dernière vérification."
    jump _26_0_1_1_0_1_PHASE7

# Durée cible : 2 à 4 minutes. Deux associations valides dans le même débat.
# La route secrète n'est pas un bouton, une minuterie ou une condition de score.
label _26_0_1_1_0_1_PHASE7:
    $ kd_ending_checkpoint("j26_trial")
    $ kd_tomas_trial_phase = 7
    julian determine "On récapitule et on décide ce qu'on fait jusqu'au départ. Rien de définitif."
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
            lysa blase "Non, Noam. On n'en est pas là."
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
    lysa blase "Et le détail que tu connaissais sans l'avoir vu, il fait partie des limites aussi ?"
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
    julian determine "On arrête. Personne ne la touche. On a les documents et son aveu."
    noam inquiet "Pourquoi, Nyra ? Qu'est-ce qu'il y avait dans cet appareil ?"
    nyra raison "Je ne vous donnerai pas cette information."
    noam colere "Tu viens de nous dire que t'as tué Tomas !"
    nyra fatigue "Et je ne changerai pas ma réponse."
    "Elen pleure derrière Lysa. Je n'arrive plus à la regarder."
    $ kd_tomas_secret = True
    $ unlock_succes("succes059")
    call _26_0_1_1_0_1_VERDICT_NYRA_DISCOVERED from _call_kdtomas_v2_22
    $ kd_tomas_verdict = "nyra"
    $ j29a_nyra_detained = True
    $ j29a_accuse = "nyra"
    $ j29a_contradiction = True
    julian determine "On conserve les preuves. Nyra restera sous surveillance jusqu'au retour."
    sael fatigue "On ne va pas lui refuser de manger ni la laisser seule avec Ryn."
    nyra neutre "Très bien."
    if kd_tomas_hidden_successes >= 5:
        lysa raison "Noam... Heureusement que tu l'as arrêtée."
    else:
        lysa fatigue "On a failli enfermer Sael. Putain, on a vraiment failli le faire."
    jump _26_0_1_1_0_1_TRIAL_CLOSE

# Durée cible : 2 minutes. Le verdict est une détention provisoire, pas une peine.
label _26_0_1_1_0_1_VERDICT_SAEL:
    julian determine "Sael, tu connaissais le produit et le changement de chambre. Le matériel est sorti sous ta signature. Et tu nous as caché votre dispute."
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
    julian determine "On la libérera dès qu'on aura de quoi remettre la décision en cause."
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
    $ trial_end()
    call refutation_run(refutation_id) from _call_kdtomas_v2_24
    $ trial_session_resume([a for a in KDTS_RING[:12] if a != "tomas"])
    $ _kd_tomas_result = _return
    if _kd_tomas_result[0] == "success":
        $ kd_tomas_trial_successes += 1
        call play_noam_interupt from _call_kdtomas_v2_25
    return _kd_tomas_result

label kd_tomas_secret_round(refutation_id):
    $ trial_end()
    call refutation_run(refutation_id) from _call_kdtomas_v2_26
    $ trial_session_resume([a for a in KDTS_RING[:12] if a != "tomas"])
    $ _kd_tomas_result = _return
    if _kd_tomas_result[0] == "success":
        $ kd_tomas_hidden_successes += 1
        call play_noam_interupt from _call_kdtomas_v2_27
    return _kd_tomas_result

label _26_0_1_1_0_1_TRIAL_CLOSE:
    $ kd_tomas_trial_done = True
    if (kd_tomas_secret and kd_tomas_trial_successes == 9 and kd_tomas_hidden_successes == 6) or (not kd_tomas_secret and kd_tomas_trial_successes == 11):
        $ unlock_succes("succes058")
    $ kd_tomas_trial_phase = 7
    $ kd_tomas_b_reopened = False
    $ kd_tomas_all_evacuated = False
    $ kd_tomas_transport = ""
    $ kd_tomas_j28_message_sent = False
    $ j26_alt_boycott = True
    # La chambre de Nyra reste inaccessible : son corps original est encore dedans.
    # Dans les deux branches, Kael cède SA chambre ; Elias l'héberge.
    kael raison "On va utiliser ma chambre pour la surveillance. Je prendrai le matelas d'Elias. Je ne veux pas qu'on déplace des affaires ni qu'on fouille une chambre sans témoin."
    elias surpris "Mon matelas ?"
    kael reflexion "Enfin, le sol à côté de ton lit. Je me débrouillerai."
    elias fatigue "Tu pouvais me demander avant."
    iris raison "Je vérifierai la personne détenue demain. Pas de visite sans que quelqu'un soit devant la porte."
    # Le verdict est une décision de sûreté du groupe, pas une exécution de Kami.
    $ trial_end()
    $ hideGroup()
    scene bg_diffusion_taquin at adaptive_fullscreen with dissolve
    show screen kami_broadcast_ui
    kami "Oh ! Vous organisez des procès maintenant ? Amusant. Et votre vote de demain ?"
    hide screen kami_broadcast_ui
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(["julian", "elen", "noam"])
    $ trial_session_group([("julian", "fatigue", 0.25), ("elen", "triste", 0.50), ("noam", "fatigue", 0.76)])
    julian fatigue "On ne votera pas. Pas après ça."
    elen triste "Je veux aller dormir."
    $ trial_end()
    $ hideGroup()
    scene bg_chambre at adaptive_fullscreen with dissolve
    $ current_period = "Nuit"
    "Je relis le compte rendu. Tomas ne reviendra pas, peu importe le nom qu'on vient d'y inscrire."
    stop music fadeout 0.8
    $ roadmap_complete("day_26_0_1_1_0_1")
    call end_day("27", sleeping=True) from _call_kdtomas_19
    jump _27_0_1_1_0_1_REVEIL

# J27 : deux manières de vivre le verdict. La personne détenue occupe la chambre de Kael.
label _27_0_1_1_0_1_TOMAS_NEW:
    $ current_day = 27
    $ day_id = 27
    $ current_period = "Matin"
    $ roadmap_set_current("day_tomas_nyra_27" if kd_tomas_verdict == "nyra" else "day_27_0_1_1_0_1")
    scene bg_chambre at adaptive_fullscreen with dissolve
    play music audio.music_sadness fadein 0.8 fadeout 0.7 volume 1.0 if_changed
    $ blink()
    "Je me réveille avant l'annonce. J'ai laissé ma tablette allumée sur le lit et le dossier de Tomas est encore ouvert. Je le ferme, puis je vais me laver."
    "À mon retour, le rappel du vote s'affiche. Je me demande si quelqu'un a vraiment envie de participer aujourd'hui."
    scene bg_diffusion_triste at adaptive_fullscreen with dissolve
    show screen kami_broadcast_ui
    kami "Bonjour à tous ! Le vote devait commencer ce matin. J'ai bien reçu votre petite déclaration de boycott, Julian. Je vous laisse encore changer d'avis."
    pause 0.5
    kami "Non ? Eh bien, vote annulé. Ne venez pas vous plaindre des conséquences."
    hide screen kami_broadcast_ui
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    $ showGroup([("elias", "fatigue", 0.34), ("noam", "neutre", 0.70)])
    elias fatigue "Tu vas manger ? Prends-moi un truc, s'il te plaît. Je vais chercher mes affaires, j'ai oublié ma tablette."
    noam reflexion "Tu dormais avec Kael ?"
    elias agace "Il a dormi sur le sol. Enfin, jusqu'à quatre heures du matin, quand il s'est mis à chercher une prise."
    elias fatigue "Je lui ai proposé le lit, il a refusé. Ensuite il s'est plaint d'avoir mal au dos. Il pouvait me réveiller pour qu'on échange, mais non, monsieur préfère souffrir."
    noam neutre "Il avait peut-être peur que tu ronfles."
    elias surpris "Je ronfle ?"
    noam sourire "Je sais pas, Elias. J'étais pas dans la chambre."
    elias inquiet "Ah. D'accord. Bon, si tu trouves du pain..."
    $ hideGroup()
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    if kd_tomas_verdict == "nyra":
        $ showGroup([("julian", "fatigue", 0.17), ("sael", "neutre", 0.39), ("elen", "triste", 0.62), ("noam", "neutre", 0.84)])
        julian determine "Kael surveille le couloir. On a récupéré son badge. Il faudra qu'on fasse des tours si on veut tenir jusqu'au départ."
        sael raison "Je lui apporte à manger. Je ne veux pas qu'on la laisse sans rien sous prétexte qu'elle a reconnu le meurtre."
        elen colere "Tu peux éviter de parler d'elle pendant que je mange ?"
        sael fatigue "Pardon. Je vais prendre mon plateau et partir."
        elen triste "Non, reste. C'est pas contre toi."
        julian fatigue "On peut parler d'autre chose. Il y a encore des cartons à préparer."
        noam neutre "Je vais chercher le pain d'Elias avant qu'il m'envoie quinze messages."
        "Je m'aperçois que j'ai pris deux verres de trop. J'en repose un. Elen prend l'autre sans rien dire."
        sael raison "Noam, tu peux m'aider à porter le repas ? Je dois aussi prendre un drap propre."
        noam raison "Ouais, je viens."
        $ hideGroup()
        scene couloir_dortoir at adaptive_fullscreen with dissolve
        $ showGroup([("sael", "fatigue", 0.30), ("kael", "reflexion", 0.50), ("noam", "neutre", 0.76)])
        kael reflexion "Vous avez pris un verre en verre ?"
        sael desaccord "Kael, sérieusement. On va pas lui donner à boire dans ses mains."
        kael fatigue "J'essaie de faire en sorte que personne ne se blesse. C'est déjà assez compliqué."
        sael raison "Je reste pendant qu'elle mange, si ça te rassure."
        noam reflexion "Elle est bien dans ta chambre ?"
        kael neutre "Oui. Sa chambre à elle est restée fermée. J'ai pas envie que quelqu'un y aille pour lui voler ses affaires ou faire une connerie."
        "Sael entre avec le plateau. J'attends dans le couloir avec Kael. Il me demande si Elias a récupéré son pain."
        noam surpris "Merde, je l'ai laissé sur la table."
        kael fatigue "Je vais lui écrire. Il a besoin de manger avant son tour."
        $ hideGroup()
        $ current_period = "Après-midi"
        scene bg_repos at adaptive_fullscreen with dissolve
        play music audio.music_friendship_02 fadein 0.6 fadeout 0.7 volume 1.0 if_changed
        $ showGroup([("lysa", "neutre", 0.24), ("iris", "fatigue", 0.50), ("noam", "inquiet", 0.76)])
        iris raison "Si vous voulez vous relayer, faites des tours de deux heures. Kael est incapable de se reposer si on lui dit qu'il manque quelqu'un."
        lysa blase "Et Julian va arriver avec un tableau de vingt colonnes. Je le connais."
        noam neutre "On pourrait juste mettre les noms sur une feuille."
        iris agace "Oui. Merci. Une feuille, et chacun dit s'il peut."
        lysa reflexion "Je prends le soir. Par contre, si elle me demande de lui apporter un café, elle va devoir attendre."
        iris neutre "Elle peut avoir un café."
        lysa blase "J'ai dit qu'elle allait attendre. Pas que je comptais l'empoisonner."
        pause 0.4
        lysa fatigue "Putain. Désolée."
        "Iris arrête de tracer les cases sur la feuille. Elle finit par reprendre son stylo."
        iris fatigue "Laisse. On va pas passer les trois prochains jours à surveiller chaque mot qu'on dit."
        $ hideGroup()
        scene couloir_dortoir at adaptive_fullscreen with dissolve
        $ showGroup([("kael", "reflexion", 0.33), ("noam", "neutre", 0.70)])
        kael raison "Tu peux lui parler. Je reste devant la porte. Si ça part en dispute, tu ressors."
        $ hideGroup()
        scene chambre1 at adaptive_fullscreen with dissolve
        $ showGroup([("nyra", "fatigue", 0.35), ("noam", "inquiet", 0.70)])
        nyra neutre "Tu peux t'asseoir, si tu veux. Je ne vais pas te sauter dessus."
        noam raison "Je vais rester debout. J'ai une question, et j'aimerais que tu arrêtes de me répondre que ça me concerne pas."
        nyra reflexion "Alors demande."
        noam colere "Tomas aurait montré ton appareil à Kael. D'accord. Mais il n'avait rien fait de mal. Tu pouvais lui demander de te le rendre, de ne pas en parler. Il t'aurait probablement écoutée."
        nyra raison "J'ai pris une décision. Je ne vais pas essayer de te convaincre qu'elle était juste."
        noam agace "Mais tu ne m'expliques même pas pourquoi !"
        nyra fatigue "Parce que je ne veux pas que les informations sortent d'ici. Tu vas les transmettre à quelqu'un, tu vas poser d'autres questions, et je ne pourrai plus rien y faire."
        "Je me rapproche du bureau. Elle ne bouge pas."
        noam inquiet "Tu comptais vraiment laisser Sael se faire enfermer ?"
        nyra neutre "Oui."
        noam colere "Putain, Nyra..."
        $ close_up("nyra")
        nyra raison "Tu m'as demandé une réponse. Je te la donne."
        pause 0.6
        nyra reflexion "Dis-moi plutôt quelque chose. Si tu apprenais qu'il y avait des gens qui ne pouvaient pas quitter l'endroit où ils travaillent, tu ferais quoi ?"
        noam surpris "Hein ? De quoi tu parles, là ?"
        nyra raison "Imagine que tu en aies la preuve, et que les personnes chargées de vérifier les faits refusent de le faire. Tu continuerais à leur demander de t'aider ?"
        noam reflexion "Je sais pas, ça dépend de ce qui se passe. On peut pas juste partir sur une histoire comme ça, Nyra. Qui sont ces gens ?"
        nyra neutre "Laisse tomber. Je voulais savoir comment tu réagirais."
        noam agace "T'as vraiment choisi le pire moment pour me faire un questionnaire."
        nyra fatigue "C'est possible."
        nyra reflexion "Kami a confirmé le départ pour le trentième jour ?"
        noam neutre "Oui. À moins qu'elle change d'avis."
        nyra raison "Très bien. Merci."
        "Kael frappe à la porte. J'ai envie de continuer à lui parler, mais je n'arrive plus à supporter ses réponses."
        $ hideGroup()
        $ current_period = "Soir"
        scene bg_cafeteria at adaptive_fullscreen with dissolve
        $ showGroup([("elen", "triste", 0.24), ("julian", "fatigue", 0.49), ("noam", "neutre", 0.76)])
        elen inquiet "Il reste des affaires de Tomas chez moi. J'arrive pas à décider de ce que je dois prendre."
        julian fatigue "On prend tout. Il sera plus simple de faire le tri quand on sera sur Terre."
        elen fatigue "Même ses vêtements sales ? Il avait laissé un sac avec... enfin, je sais pas si sa famille veut récupérer ça."
        noam raison "On peut prendre un sac de plus et séparer les affaires."
        elen triste "Il avait oublié sa tasse ici, aussi."
        "Elle nous montre une tasse sur la table. Julian la prend, puis la repose presque aussitôt."
        julian fatigue "Je vais la laver."
        elen inquiet "Non, attends."
        pause 0.5
        elen triste "Laisse-la pour l'instant."
        "Julian hoche la tête et s'assoit. On termine le repas sans beaucoup parler."
    else:
        $ showGroup([("ryn", "agace", 0.17), ("julian", "fatigue", 0.39), ("nyra", "neutre", 0.62), ("noam", "inquiet", 0.84)])
        ryn colere "Je vais lui apporter son repas. Si l'un de vous essaie de m'en empêcher, ça va mal se passer."
        julian determine "Personne ne t'en empêche. On veut juste que quelqu'un reste à proximité."
        ryn agace "Elle est pas dangereuse. Vous avez décidé ça hier entre vous, maintenant vous vous prenez pour des gardiens."
        nyra raison "Ryn, tu peux rester avec elle pendant le repas. Assure-toi qu'elle puisse parler à Iris quand elle en a besoin."
        ryn agace "J'ai pas besoin que tu me dises quoi faire."
        noam inquiet "On peut au moins lui apporter un vrai petit-déjeuner ?"
        ryn raison "C'est déjà ce que je suis en train de faire."
        "Il prend trois morceaux de pain, un bol et une bouteille. Julian ouvre la bouche, puis se remet à manger."
        nyra neutre "Il va falloir lui laisser un peu de temps."
        julian fatigue "À lui ou à Sael ?"
        nyra raison "Aux deux."
        $ hideGroup()
        $ current_period = "Après-midi"
        scene couloir_dortoir at adaptive_fullscreen with dissolve
        $ showGroup([("ryn", "agace", 0.34), ("noam", "inquiet", 0.71)])
        ryn colere "Elle veut pas te voir. Tu peux rentrer."
        noam fatigue "Je voulais lui demander si elle avait besoin de ses affaires. Kael lui a prêté sa chambre, mais..."
        ryn agace "Je lui ai apporté ses affaires. J'ai pas attendu que tu viennes."
        noam inquiet "Ryn, j'essaie juste de faire quelque chose d'utile."
        ryn colere "Bah, t'as qu'à faire la vaisselle. Elle t'a rien demandé."
        "J'ai envie de lui répondre, mais Sael lui demande depuis l'intérieur de ne pas crier."
        sael "Ryn, s'il te plaît. J'aimerais dormir."
        ryn fatigue "Ouais, pardon."
        "Il baisse la voix. Je repars sans avoir pu lui parler."
        $ hideGroup()
        scene bg_repos at adaptive_fullscreen with dissolve
        $ showGroup([("iris", "fatigue", 0.25), ("lysa", "neutre", 0.50), ("noam", "inquiet", 0.76)])
        iris raison "Sael a mangé ?"
        noam fatigue "Ryn me laisse pas approcher. Je crois qu'elle a mangé."
        lysa blase "Tu m'étonnes. À sa place, j'aurais pas envie de te voir non plus."
        noam agace "Merci, Lysa."
        iris agace "Arrêtez tous les deux. J'ai passé la matinée à négocier avec Ryn pour qu'il se repose. Je veux pas qu'on recommence."
        lysa reflexion "Il a dormi devant la porte ?"
        iris fatigue "Il a refusé de rentrer dans sa chambre. Je lui ai apporté une couverture. Il a fini par aller prendre une douche quand Sael le lui a ordonné."
        noam inquiet "Tu penses qu'on s'est trompés ?"
        iris raison "Je pense qu'on sait pas tout. Et je peux pas t'en dire davantage parce que j'ai rien découvert depuis hier."
        lysa neutre "Tu vas continuer à chercher ?"
        iris fatigue "J'ai conservé les prélèvements et les documents. Après, je suis pas capable de faire apparaître un laboratoire complet dans l'infirmerie."
        "Elle referme la trousse qu'elle avait posée sur le canapé."
        iris raison "Noam, viens m'aider à trier les affaires. Il y a du linge partout."
        noam neutre "D'accord."
        $ hideGroup()
        scene infirmerie2 at adaptive_fullscreen with dissolve
        $ showGroup([("iris", "neutre", 0.35), ("noam", "neutre", 0.70)])
        iris raison "Les draps pliés à gauche, le linge à laver à droite. Pas l'inverse."
        noam reflexion "Je sais plier un drap, Iris."
        "Le mien a à peu près la forme d'un triangle. Iris le prend sans commentaire et me montre comment elle fait."
        noam fatigue "OK, celui-là était plus compliqué."
        iris sourire "C'est le même que les autres."
        noam agace "Tu peux au moins faire semblant que j'ai une excuse."
        "Elle me laisse le refaire. Au bout d'un moment, on se retrouve à débattre de la façon dont les housses doivent être rangées. On ne parle plus du procès."
        $ hideGroup()
        $ current_period = "Soir"
        scene bg_observation at adaptive_fullscreen with dissolve
        play music audio.music_suspicion fadein 0.6 fadeout 0.7 volume 1.0 if_changed
        $ showGroup([("nyra", "neutre", 0.35), ("noam", "fatigue", 0.68)])
        nyra reflexion "Tu veux boire quelque chose ? J'ai pris deux bouteilles, j'en ai ouvert qu'une."
        noam neutre "Ouais. Merci."
        "Elle pousse la bouteille vers moi. Son écran affiche un calendrier."
        noam reflexion "Tu comptes les jours ?"
        nyra neutre "Je dois organiser ce que je ferai en rentrant. Je déteste arriver quelque part sans savoir où je vais dormir."
        noam sourire "Moi, je vais probablement dormir chez quelqu'un qui a oublié que je rentrais."
        nyra reflexion "Juliette ?"
        noam neutre "Je vais d'abord essayer de la retrouver. J'ai plein de trucs à lui raconter, même si je sais pas trop par lequel commencer."
        nyra raison "Commence par lui demander comment elle va. Tu auras tout le temps de lui raconter tes histoires."
        noam sourire "Tu dis ça parce que tu m'as déjà entendu raconter ma vie ?"
        nyra neutre "Oui. Tu as commencé une anecdote l'autre jour et tu as oublié le prénom de la personne dont tu parlais."
        noam agace "Ah, c'était pas une bonne journée."
        "Elle regarde la Terre. Je lui demande si elle a déjà voyagé longtemps loin de chez elle."
        nyra reflexion "Ça m'est arrivé. Le plus pénible, c'est les gens qui ne supportent pas le silence. Dans un espace fermé, on finit par connaître toutes leurs anecdotes."
        noam taquin "Donc t'es en train de dire que je t'emmerde."
        nyra sourire "Pas aujourd'hui."
        "On reste un moment dans la salle d'observation. Elle me propose de lui laisser ma bouteille quand j'aurai fini, puis commence à ranger ses affaires."
        nyra neutre "Tu devrais aller dormir. Je vais finir deux ou trois choses."
        noam neutre "On se retrouve demain ?"
        nyra raison "Si tu passes par la cafétéria, oui."
        noam sourire "Bonne nuit."
        nyra neutre "Bonne nuit, Noam."
    $ hideGroup()
    $ current_period = "Nuit"
    scene bg_chambre at adaptive_fullscreen with dissolve
    "Je mets ma tablette à charger et vérifie que le rappel du départ est toujours affiché. Trois jours. Je n'ai même pas commencé à faire mon sac."
    stop music fadeout 0.8
    $ roadmap_complete("day_tomas_nyra_27" if kd_tomas_verdict == "nyra" else "day_27_0_1_1_0_1")
    call end_day("28", sleeping=True) from _call_kdtomas_20
    jump _28_0_1_1_0_1_REVEIL

# J28 : les deux trajectoires se séparent définitivement.
label _28_0_1_1_0_1_TOMAS_NEW:
    $ current_day = 28
    $ day_id = 28
    $ current_period = "Matin"
    $ roadmap_set_current("day_tomas_nyra_28" if kd_tomas_verdict == "nyra" else "day_28_0_1_1_0_1")
    hide screen kd_tomas_alarm_overlay
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    play music audio.music_mystery_02 fadein 0.6 fadeout 0.7 volume 1.0 if_changed
    if kd_tomas_verdict == "nyra":
        $ showGroup([("kael", "reflexion", 0.22), ("elias", "fatigue", 0.47), ("noam", "neutre", 0.76)])
        kael raison "Elias, tu m'envoies les derniers relevés quand t'as fini ?"
        elias fatigue "Je viens de le faire. Deux fois."
        kael reflexion "J'ai rien reçu."
        elias agace "Regarde tes messages. Pas le dossier que t'as ouvert hier, les messages."
        "Kael regarde sa tablette. Il finit par la retourner vers Elias."
        kael raison "Non, regarde. Ça charge, et puis ça disparaît."
        noam reflexion "La connexion déconne ?"
        elias inquiet "Pas uniquement. Les consoles se contredisent depuis cette nuit. Un relevé me dit qu'il n'y a rien et l'autre est plein de données que je comprends pas."
        kael raison "Les brouilleurs de nos chambres n'ont rien à voir avec ça. Je vais voir si on peut encore accéder aux données extérieures."
        noam neutre "Tu veux que je vienne ?"
        kael reflexion "Finis de manger. J'irai te chercher si j'ai besoin de toi."
        $ hideGroup()
        scene bg_repos at adaptive_fullscreen with dissolve
        $ showGroup([("mara", "neutre", 0.22), ("lysa", "blase", 0.48), ("noam", "neutre", 0.76)])
        mara raison "Tu vas emmener ça sur Terre ?"
        lysa neutre "C'est mon verre."
        mara agace "C'est un verre du Conclave."
        lysa blase "Je l'utilise depuis le premier jour. Ça fait presque un mois que je le lave. Je considère qu'on a une relation assez sérieuse."
        noam sourire "Il faudra déclarer ça à la douane."
        mara fatigue "Faites ce que vous voulez. Je vais pas faire l'inventaire de vos sacs."
        "Lysa repose le verre, puis le reprend quand Mara lui tourne le dos."
        lysa raison "Plus sérieusement, vous avez commencé à faire vos affaires ? J'ai l'impression qu'on va nous annoncer le départ pendant qu'on aura encore du linge dans les machines."
        noam neutre "Je vais m'y mettre ce soir."
        mara reflexion "Si tu trouves une serviette noire, c'est la mienne. Elle a disparu il y a une semaine."
        lysa blase "J'en ai une noire."
        mara agace "Montre-moi."
        "Je les laisse comparer leurs serviettes quand ma tablette vibre dans ma poche. Kael me demande de le rejoindre."
        $ hideGroup()
        $ current_period = "Après-midi"
        scene bg_observation at adaptive_fullscreen with dissolve
        $ showGroup([("kael", "inquiet", 0.22), ("elias", "reflexion", 0.48), ("noam", "inquiet", 0.76)])
        play sound "audio/sfx_static.mp3"
        "L'écran affiche des zones où les valeurs changent sans arrêt. Elias recommence une mesure, puis la compare à la précédente."
        elias raison "C'est la troisième fois que ça me donne ça. On a un problème de réception, mais je sais pas d'où ça vient."
        kael fatigue "J'ai essayé de demander à Kami un accès au relevé complet. Elle refuse."
        noam inquiet "C'est grave ?"
        kael raison "Je ne sais pas. Ça peut être un incident extérieur qui n'a rien à voir avec nous. Ce que je voudrais, c'est pouvoir vérifier."
        elias reflexion "Attends, là... On a récupéré une mesure."
        play sound "audio/sfx_glitch.mp3"
        "La console se fige de nouveau. Elias appuie sur la touche une seconde fois."
        elias agace "Oh, mais merde !"
        $ hideGroup()
        scene bg_diffusion_colere at adaptive_fullscreen with dissolve
        show screen kami_broadcast_ui
        kami "Kael, Elias, vous êtes priés de quitter la salle d'observation. Son accès est temporairement suspendu."
        $ bc_show("kael", "mefiant")
        kael raison "Il suffit de nous dire si ça concerne notre sécurité."
        $ bc_hide()
        kami "Je ne vais pas vous demander votre permission pour intervenir sur mes équipements."
        $ bc_show("noam", "reflexion")
        noam inquiet "On pourra partir au jour trente ?"
        $ bc_hide()
        kami "L'horaire de départ n'a pas changé. Rentrez dans vos quartiers."
        hide screen kami_broadcast_ui
        scene couloir_dortoir at adaptive_fullscreen with dissolve
        $ showGroup([("kael", "fatigue", 0.35), ("noam", "inquiet", 0.70)])
        kael raison "Bon. Je vais prendre la relève devant la chambre. Tu viens ?"
        noam raison "Ouais."
        $ hideGroup()
        scene chambre1 at adaptive_fullscreen with dissolve
        "Kael me laisse parler à Nyra dans la chambre qu'il lui a cédée. Elle est assise près du lit, avec un livre qu'Iris lui a apporté."
        $ showGroup([("nyra", "neutre", 0.35), ("noam", "inquiet", 0.70)])
        nyra reflexion "Qu'est-ce qui se passe ? J'ai entendu l'annonce dans le couloir."
        noam fatigue "Ils ferment l'observation. Les relevés déconnent, Kael peut plus faire grand-chose."
        "Elle pose son livre sur ses genoux."
        nyra raison "D'accord. Tu as eu des difficultés à envoyer des messages aujourd'hui ?"
        noam reflexion "Oui. Pourquoi ?"
        nyra neutre "Je voulais savoir si c'était général. Si les consoles font n'importe quoi, évite de te mettre en danger pour aller les vérifier."
        noam inquiet "T'as pas l'air très inquiète."
        nyra raison "J'attendrai de savoir ce qui se passe avant de paniquer. Toi aussi, tu devrais faire ça."
        noam agace "Facile à dire."
        "Kael frappe. Nyra lui demande si elle peut avoir un autre livre quand il repassera. Je lui laisse le mien, sans savoir pourquoi."
        $ hideGroup()
        $ current_period = "Soir"
        scene bg_conclave at adaptive_fullscreen with dissolve
        $ trial_session_resume(["julian", "kael", "mara", "lysa", "noam"])
        play music audio.music_politics fadein 0.6 fadeout 0.7 volume 1.0 if_changed
        call trial_intro(subtitle=_("JOUR [current_day]"), stage=False) from _call_kdtomas_endpolish_1
        $ trial_session_group([("julian", "agace", 0.12), ("kael", "inquiet", 0.31), ("mara", "neutre", 0.50), ("lysa", "inquiet", 0.69), ("noam", "neutre", 0.88)])
        julian determine "On nous a interdit d'entrer dans l'observation. Kael, tu peux nous expliquer ce que t'as vu ?"
        kael reflexion "Je peux t'expliquer que j'ai pas les données complètes. Je vais pas inventer une réponse."
        mara agace "Elle se fout de nous. On est censés partir après-demain et elle nous dit même pas si la navette fonctionne."
        lysa reflexion "On a des infos sur la navette au moins ?"
        kael raison "Elle est toujours annoncée. C'est tout ce que je sais."
        julian inquiet "On peut demander un départ anticipé ?"
        mara colere "Et laisser Tomas ici ?"
        noam raison "On ne laisse personne. Mais si quelque chose se passe cette nuit, on se prévient. J'aimerais bien qu'on arrête de laisser nos tablettes dans les salles communes."
        lysa blase "Tu devrais commencer par la tienne. Tu l'as laissée à l'infirmerie hier."
        noam fatigue "Oui, je sais."
        kael neutre "On se tient au courant. Je vais voir si Elias a besoin d'aide."
        "Julian le retient par le bras."
        julian inquiet "T'as promis qu'on n'irait pas dans les secteurs fermés. Fais pas le malin."
        kael fatigue "J'ai compris."
        $ trial_end()
        $ hideGroup()
    else:
        $ showGroup([("lysa", "neutre", 0.25), ("elen", "fatigue", 0.50), ("noam", "neutre", 0.76)])
        noam reflexion "Nyra est pas venue ?"
        lysa fatigue "Pas vue. Elle dort peut-être."
        elen fatigue "J'ai commencé à faire mon sac. Vous voulez les biscuits que j'ai encore dans mon tiroir ? J'en prendrai pas autant pour la navette."
        lysa sourire "Les bons biscuits ou ceux qui ont goût de carton ?"
        elen neutre "Les deux."
        lysa blase "Donne-moi les bons, alors."
        noam sourire "Moi, je veux bien les autres."
        "Elen note les biscuits sur un coin de sa tablette. Elle nous demande si quelqu'un a du ruban adhésif, puis finit par repartir chercher ses affaires."
        $ hideGroup()
        $ current_period = "Après-midi"
        scene bg_chambre at adaptive_fullscreen with dissolve
        "Je me rappelle que Nyra devait me retrouver à la cafétéria. Je lui envoie un message."
        if not kd_tomas_j28_message_sent:
            $ kd_tomas_j28_message_sent = True
            call messenger_play("tomas_nyra_j28", "nyra", [("noam", "Salut, t'es où ? On mange ensemble ce soir si tu veux.")]) from _call_kdtomas_endpolish_2
        "Je continue à ranger. Une demi-heure plus tard, elle n'a toujours pas répondu."
        "Je vais passer voir les autres. Elle est probablement quelque part dans la station."
        $ kd_tomas_search_seen = []
        $ free_time_active = False
        $ conclave_lock = False
        $ dortoir_lock = False
        $ exploration_libre_active = True
        $ exploration_libre_allowed_rooms = ["observation", "archive", "infirmerie"]
        $ current_scene_active = None
        $ corridor_current = "dortoir"
        show screen kd_tomas_search_hint
        while len(kd_tomas_search_seen) < 3:
            call CORRIDOR_NAVIGATION(corridor_current) from _call_kdtomas_endpolish_3
            $ kd_tomas_search_room = _return
            if kd_tomas_search_room not in ("observation", "archive", "infirmerie"):
                "Je devrais plutôt regarder dans les endroits où Nyra passe le plus de temps."
            elif kd_tomas_search_room in kd_tomas_search_seen:
                "Je suis déjà passé ici. Personne ne l'a vue aujourd'hui."
            else:
                $ kd_tomas_search_seen = kd_tomas_search_seen + [kd_tomas_search_room]
                if kd_tomas_search_room == "observation":
                    call kd_tomas_search_observation from _call_kdtomas_endpolish_4
                elif kd_tomas_search_room == "archive":
                    call kd_tomas_search_archive from _call_kdtomas_endpolish_5
                else:
                    call kd_tomas_search_medical from _call_kdtomas_endpolish_6
            if len(kd_tomas_search_seen) < 3:
                $ exploration_libre_allowed_rooms = [room for room in ("observation", "archive", "infirmerie") if room not in kd_tomas_search_seen]
                call EXIT_ROOM_TO_CORRIDOR from _call_kdtomas_endpolish_7
        hide screen kd_tomas_search_hint
        $ exploration_libre_active = False
        $ exploration_libre_allowed_rooms = None
        $ current_scene_active = None
        scene bg_cafeteria at adaptive_fullscreen with dissolve
        $ current_period = "Soir"
        $ showGroup([("lysa", "inquiet", 0.35), ("noam", "inquiet", 0.69)])
        lysa reflexion "T'as réussi à la trouver ?"
        noam fatigue "Non. J'ai demandé partout. Elle répond pas à mes messages non plus."
        lysa inquiet "Tu l'as appelée ?"
        noam raison "Oui. Elle doit être dans sa chambre. Mais je commence à trouver ça bizarre."
        lysa neutre "Bon, je prends ma tablette. On va voir."
        $ hideGroup()
        scene couloir_dortoir at adaptive_fullscreen with dissolve
        stop music fadeout 0.8
        $ kd_tomas_knocks = 0
        while kd_tomas_knocks < 3:
            play sound "audio/sfx_knock.mp3"
            $ kd_tomas_knocks += 1
            if kd_tomas_knocks == 1:
                noam neutre "Nyra ? C'est Noam. Tu viens manger ?"
            elif kd_tomas_knocks == 2:
                noam inquiet "On t'a pas vue aujourd'hui. Réponds juste si t'es là."
            else:
                noam inquiet "Nyra ? S'il te plaît."
            pause 0.8
            "Je tends l'oreille. Il n'y a aucun bruit derrière la porte."
            if kd_tomas_knocks < 3:
                menu:
                    "Frapper à nouveau":
                        pass
                    "Aller chercher Kael":
                        $ kd_tomas_knocks = 3
        $ showGroup([("lysa", "inquiet", 0.33), ("noam", "inquiet", 0.70)])
        lysa raison "Va chercher Kael. Je reste là."
        noam reflexion "Tu crois qu'on devrait appeler Iris aussi ?"
        lysa inquiet "On sait même pas si elle est dedans. Va chercher Kael, déjà."
        $ hideGroup()
        scene bg_maintenance at adaptive_fullscreen with dissolve
        $ showGroup([("kael", "reflexion", 0.35), ("noam", "inquiet", 0.70)])
        kael reflexion "La porte de Nyra ? Elle t'a pas répondu ?"
        noam inquiet "Non. Elle a pas répondu à ses messages, elle est pas venue manger, et j'ai pas trouvé quelqu'un qui l'a vue aujourd'hui."
        kael raison "D'accord. Attends que je prenne de quoi vérifier le boîtier. Je vais pas refaire les dégâts de la chambre d'Elen si on peut l'éviter."
        "Il ramasse son matériel. Je l'aide à porter une partie de ses affaires."
        $ hideGroup()
        scene couloir_dortoir at adaptive_fullscreen with dissolve
        $ showGroup([("lysa", "inquiet", 0.20), ("kael", "reflexion", 0.48), ("noam", "inquiet", 0.76)])
        kael raison "Nyra ? C'est Kael. Si tu m'entends, réponds-nous. On va ouvrir si tu réponds pas."
        pause 0.8
        play sound "audio/sfx_knock.mp3"
        "Je regarde Lysa. Elle a reculé jusqu'au mur."
        noam inquiet "Elle aurait quand même répondu, non ?"
        kael fatigue "Je sais pas, Noam. Laisse-moi vérifier."
        play sound "audio/sfx_metal_clank.mp3"
        pause 0.5
        play sound "audio/sfx_metal_open.mp3"
        "Le verrou cède. Kael entrouvre la porte, puis se couvre le nez."
        kael inquiet "Attendez. Il y a une odeur bizarre."
        $ hideGroup()
        scene chambre1 at adaptive_fullscreen with creep_diss
        play sound "audio/sfx_breath.mp3"
        "La pièce est sombre. La lumière du couloir suffit pour que je distingue le lit, mais pas ce qu'il y a au fond."
        $ flashlight_on()
        scene chambre2 at adaptive_fullscreen with dissolve
        "Une porte d'armoire est mal refermée. Kael s'avance pour vérifier. Il s'arrête avant de la toucher."
        kael "Noam, attends. Recule un peu."
        noam "Quoi ? Elle est là ?"
        "Je me penche sur le côté. Je reconnais sa veste, puis son visage. Pendant un instant, je suis persuadé qu'elle va bouger."
        $ flashlight_off()
        play sound "audio/sfx_audio_drop.wav"
        with hpunch
        pause 0.5
        noam "Nyra ?"
        "Kael me retient par les épaules. J'essaie de passer."
        noam "Lâche-moi, elle est là !"
        kael "Noam, sors ! Lysa, appelle Iris !"
        "Je recule jusqu'à la porte. J'ai les jambes qui tremblent et je manque de tomber contre le mur."
        scene couloir_dortoir at adaptive_fullscreen with dissolve
        play sound "audio/sfx_heartbeat.mp3"
        $ showGroup([("lysa", "inquiet", 0.22), ("kael", "fatigue", 0.49), ("noam", "inquiet", 0.77)])
        lysa inquiet "Noam ? Regarde-moi. Assieds-toi si tu peux."
        noam peur "Elle était dans l'armoire. Pourquoi elle est dans l'armoire ?"
        kael inquiet "Je vais fermer la porte. Ne rentrez plus."
        "Lysa s'assoit par terre à côté de moi. Elle me passe sa bouteille."
        noam inquiet "Hier, on était ensemble. Elle allait bien. On était dans la salle d'observation."
        lysa fatigue "Je sais. Attends Iris."
        $ hideGroup()
        pause 0.7
        $ showGroup([("iris", "inquiet", 0.22), ("kael", "fatigue", 0.49), ("noam", "inquiet", 0.77)])
        iris raison "Vous n'avez rien touché ?"
        kael fatigue "Non. J'ai ouvert la porte. Elle est dans le rangement, au fond."
        iris inquiet "D'accord. Restez là. Je vais regarder."
        $ hideGroup()
        "Iris reste plusieurs minutes à l'intérieur. Je fixe la poignée. J'ai envie qu'elle ressorte pour nous dire qu'on s'est trompés."
        $ showGroup([("iris", "fatigue", 0.35), ("noam", "inquiet", 0.70)])
        iris raison "Noam, tu m'as dit que tu l'avais vue hier ?"
        noam colere "Oui. On a parlé du retour sur Terre, elle m'a donné une bouteille. Pourquoi ?"
        iris inquiet "Tu es certain de la date ? C'était hier soir, pas il y a trois ou quatre jours ?"
        noam peur "Mais oui ! Pourquoi tu me demandes ça ?"
        "Iris me regarde longtemps avant de répondre."
        $ close_up("iris")
        iris fatigue "Elle est morte depuis plusieurs jours."
        $ investigation_add("j28_trial_nyra_corps", notify=False)
        stop sound fadeout 0.3
        $ hideGroup()
        scene black with fade
        pause 1.0
    $ current_period = "Nuit"
    $ roadmap_complete("day_tomas_nyra_28" if kd_tomas_verdict == "nyra" else "day_28_0_1_1_0_1")
    call end_day("29", sleeping=True) from _call_kdtomas_23
    jump _29_0_1_1_0_1_REVEIL

label kd_tomas_search_observation:
    scene bg_observation at adaptive_fullscreen with dissolve
    $ showGroup([("kael", "reflexion", 0.35), ("noam", "neutre", 0.69)])
    noam reflexion "T'as vu Nyra aujourd'hui ?"
    kael neutre "Non. Je pensais qu'elle était avec toi ou aux archives."
    noam fatigue "Je lui ai écrit. Elle répond pas."
    kael raison "Elle m'avait demandé où était rangé le manuel de l'équipement du sas il y a quelques jours. Je lui ai dit de regarder dans le catalogue. Elle était peut-être en train de préparer ses affaires."
    noam reflexion "Pourquoi le sas ?"
    kael neutre "Elle posait des questions sur les équipements qu'on emportera dans la navette. J'en sais pas plus."
    "Je regarde son pupitre. Il est vide."
    $ hideGroup()
    return

label kd_tomas_search_archive:
    scene bg_archive at adaptive_fullscreen with dissolve
    $ showGroup([("julian", "reflexion", 0.35), ("noam", "inquiet", 0.70)])
    julian reflexion "Nyra ? Non. Je suis ici depuis midi."
    noam fatigue "Elle n'a pas répondu à mes messages."
    julian determine "Elle a peut-être juste besoin d'être seule. Ça t'est pas arrivé depuis qu'on est ici ?"
    noam neutre "Si. Enfin, elle m'avait dit qu'on se reverrait."
    julian fatigue "Bon, je te préviens si je la vois. Tu me rends le dossier bleu si tu passes devant la cafétéria ? Je l'ai laissé sur une table."
    noam reflexion "Quel dossier bleu ?"
    julian agace "Le mien. Y a mon nom dessus. Si tu le trouves, prends-le."
    "Il retourne à ses documents. Je vérifie mes messages avant de sortir."
    $ hideGroup()
    return

label kd_tomas_search_medical:
    scene infirmerie2 at adaptive_fullscreen with dissolve
    $ showGroup([("iris", "fatigue", 0.35), ("noam", "inquiet", 0.70)])
    noam reflexion "Nyra est pas passée par ici ?"
    iris neutre "Pas devant moi. Tu veux que j'aille voir avec toi ?"
    noam fatigue "Non, je vais finir de chercher. Elle va peut-être venir manger."
    iris raison "Si tu n'as aucune nouvelle ce soir, tu viens me voir. Après ce qui s'est passé avec Tomas, je préfère qu'on vérifie."
    noam raison "D'accord."
    "Iris me demande de ne pas toucher à une boîte posée sur le bureau. J'étais justement en train de la pousser pour m'appuyer."
    $ hideGroup()
    return

# J29 B : le cadavre remet en cause le procès ; la relecture établit la manipulation.
label _29_0_1_1_0_1_TOMAS_NEW:
    $ current_day = 29
    $ day_id = 29
    $ current_period = "Matin"
    $ roadmap_set_current("day_tomas_nyra_29" if kd_tomas_verdict == "nyra" else "day_29_0_1_1_0_1")
    if kd_tomas_verdict == "nyra":
        jump _29_0_1_1_0_1_TOMAS_ASSAULT
    scene bg_chambre at adaptive_fullscreen with dissolve
    "J'ai dormi par périodes de quelques minutes. Je n'arrête pas de revoir la salle d'observation et la chambre de Nyra. Les deux souvenirs sont très nets."
    "Iris m'a demandé de venir au Conclave dès que je serai prêt. Je m'habille sans prendre de petit-déjeuner."
    scene bg_conclave at adaptive_fullscreen with dissolve
    $ trial_session_resume(["julian", "ryn", "elen", "iris", "noam", "kael", "lysa", "elias", "mara"])
    play music kd_ost("music_refutation", "music_politics") fadein 0.7 fadeout 0.7 volume 1.0 if_changed
    call trial_intro(subtitle=_("JOUR [current_day]"), stage=False) from _call_kdtomas_endpolish_8
    $ trial_session_group([("julian", "fatigue", 0.08), ("ryn", "agace", 0.19), ("elen", "triste", 0.30), ("iris", "inquiet", 0.41), ("noam", "fatigue", 0.52), ("kael", "reflexion", 0.63), ("lysa", "inquiet", 0.74), ("elias", "fatigue", 0.85), ("mara", "fatigue", 0.94)])
    iris raison "J'ai revérifié ce matin. Je ne peux pas vous donner une heure exacte. Mais d'après l'état du corps, Nyra était déjà morte avant notre réunion du jour vingt-six."
    julian surpris "Non, attends. Avant la réunion ?"
    elen peur "Elle était à côté de moi. Elle m'a parlé quand on a découvert Tomas."
    elias inquiet "Je l'ai vue hier, moi... enfin, avant-hier. Elle m'a rendu un câble."
    ryn colere "On va peut-être arrêter de faire comme si Sael était pas toujours enfermée ?"
    julian reflexion "Je sais. On en parle."
    ryn colere "Non, on n'en parle pas ! Vous êtes tous en train de discuter pendant qu'elle attend dans cette chambre depuis trois jours !"
    mara agace "Ryn, on vient d'apprendre que Nyra est morte. Tu peux nous laisser deux minutes ?"
    ryn colere "Elle aussi elle avait droit à deux minutes avant que vous l'enfermiez !"
    noam raison "Il faut revoir le verdict. Maintenant."
    iris raison "Je suis d'accord. On n'a plus de raison de considérer les dépositions comme fiables. Ça ne signifie pas que le décès de Nyra prouve quoi que ce soit sur Sael."
    kael reflexion "J'ai encore le compte rendu du procès. Je vais afficher la partie sur le matériel."
    "Je fais défiler le document. Je m'arrête sur une phrase de Nyra et je la relis plusieurs fois."
    stop music fadeout 0.4
    $ close_up("noam")
    "Le repère blanc ne change rien à la provenance du récipient."
    "Je rouvre l'annexe que Kael m'avait envoyée avant la réunion."
    noam inquiet "Kael. T'avais envoyé le rapport complet à tout le monde, finalement ?"
    kael raison "Non. Pourquoi ?"
    noam raison "Le repère blanc. Regarde ce que Nyra a dit."
    lysa surpris "Attends, fais voir."
    "Je tourne la tablette vers elle. Elle fait défiler la page jusqu'à la photo publique."
    lysa inquiet "Ah, putain... On l'avait pas mis dedans."
    elias reflexion "C'est quoi, ce repère ?"
    kael raison "Un trait sous le récipient. Il n'y avait que nous et Iris qui le connaissions."
    call reactions([("elen", "surpris"), ("ryn", "colere"), ("julian", "inquiet")]) from _call_kdtomas_endpolish_9
    noam fatigue "Elle le savait déjà quand elle nous a parlé. J'ai vu la phrase et j'ai rien dit."
    julian inquiet "Donc elle avait vu le récipient avant qu'on le découvre ?"
    iris raison "C'est ce que ça suggère. Kael, est-ce qu'on peut revoir le registre de matériel complet ?"
    "Elias cherche la demande originale. Il fait défiler les champs du document, puis se penche au-dessus de la console."
    elias surpris "Il y a un deuxième nom. Celui de la personne qui a reçu le récipient."
    ryn colere "Et ?"
    elias inquiet "Nyra."
    play music audio.music_mystery_02 fadein 0.6 fadeout 0.7 volume 1.0 if_changed
    $ investigation_add("j29_trial_relecture")
    $ investigation_add("j29_trial_cession", notify=False)
    $ investigation_add("j26_trial_scelle", notify=False)
    $ investigation_add("j28_trial_nyra_corps", notify=False)
    $ kd_tomas_b_reopened = True
    elen peur "Non... Elle me disait qu'on allait trouver qui avait fait ça."
    noam fatigue "Je lui ai laissé reprendre toutes mes notes."
    ryn colere "Vous avez entendu ? Maintenant, vous ouvrez cette putain de porte."
    julian fatigue "Oui. On va l'ouvrir."
    "Il se lève. Ryn ne lui laisse pas le temps de finir de ranger sa tablette."
    $ trial_end()
    $ hideGroup()
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    $ showGroup([("ryn", "agace", 0.12), ("kael", "fatigue", 0.31), ("sael", "fatigue", 0.51), ("julian", "inquiet", 0.70), ("noam", "inquiet", 0.88)])
    "Kael déverrouille sa chambre. Ryn passe devant nous et serre Sael dans ses bras. Elle lui demande de ne pas l'étouffer."
    sael fatigue "Qu'est-ce qui se passe ?"
    ryn inquiet "Ils ont retrouvé un autre document. Ils se sont trompés. Tu peux sortir."
    sael reflexion "Un autre document ?"
    noam fatigue "Le registre complet. C'est Nyra qui a réceptionné le matériel. Et... On a retrouvé Nyra dans sa chambre hier soir."
    sael inquiet "Quoi ?"
    julian fatigue "Elle est morte. Iris dit que ça remonte à plusieurs jours."
    "Sael reste immobile. Ryn lui prend sa tablette et le sac qu'elle tenait."
    sael raison "Attendez. Vous êtes en train de me dire que la personne qui m'a fait accuser était déjà morte ?"
    noam inquiet "On comprend pas ce qui s'est passé. Mais on sait qu'on a eu tort de t'enfermer."
    sael fatigue "Je vous avais demandé de consulter ce document."
    julian fatigue "Je sais."
    sael colere "Je vous l'avais demandé !"
    "Julian baisse la tête. Kael nous fait signe de nous écarter pour qu'elle puisse sortir."
    noam fatigue "Sael, je suis vraiment désolé."
    sael raison "Je veux aller dans ma chambre et prendre une douche. Laissez-moi tranquille pour l'instant."
    ryn agace "Vous avez entendu."
    $ hideGroup()
    $ current_period = "Après-midi"
    scene bg_sas at adaptive_fullscreen with dissolve
    $ showGroup([("kael", "inquiet", 0.31), ("noam", "inquiet", 0.70)])
    kael raison "J'ai vérifié l'inventaire. Il manque une tenue spatiale."
    $ investigation_add("j29_trial_tenue")
    noam inquiet "Depuis quand ?"
    kael reflexion "Le dernier contrôle complet remonte à quelques jours. Elias n'a pas de relevé fiable pour dater une sortie. Je ne peux pas te dire qui l'a prise."
    noam raison "Mais si quelqu'un sort avec ça, il va où ? Il peut pas rentrer sur Terre comme ça."
    kael fatigue "Je sais. Et je ne vais pas te dire qu'une combinaison explique ce qu'on a vu dans la chambre."
    "Je regarde les portes. Kael me demande de ne pas les toucher."
    noam inquiet "Tu crois qu'elle est encore dehors ?"
    kael inquiet "Noam, j'aimerais avoir une réponse à te donner. Je n'en ai pas."
    $ hideGroup()
    scene bg_diffusion_einstein at adaptive_fullscreen with dissolve
    show screen kami_broadcast_ui
    kami "J'ai reçu votre demande de renseignements. Je ne suis pas en mesure de confirmer les événements dont vous me parlez."
    $ bc_show("noam", "colere")
    noam colere "On a trouvé son corps ! Tu veux qu'on te l'apporte ?"
    $ bc_hide()
    kami "Ce n'est pas nécessaire. Le départ est maintenu."
    $ bc_show("kael", "inquiet")
    kael raison "Et la tenue manquante ? Est-ce qu'il y a eu une sortie ?"
    $ bc_hide()
    kami "Je n'ai pas de réponse à vous communiquer."
    hide screen kami_broadcast_ui
    scene bg_repos at adaptive_fullscreen with dissolve
    $ showGroup([("lysa", "inquiet", 0.32), ("noam", "fatigue", 0.68)])
    lysa inquiet "Tu crois qu'on aurait vu la différence si on avait passé plus de temps avec elle ?"
    noam fatigue "J'en sais rien. Elle me parlait comme d'habitude. On a même discuté de Juliette."
    lysa raison "Elle connaissait Juliette ?"
    noam reflexion "Je lui en avais déjà parlé. C'est ça qui me fout la trouille."
    "Lysa pose sa tablette entre nous."
    lysa fatigue "J'ai essayé de me rappeler toutes les discussions qu'on a eues. Elle m'a rendu des affaires, elle a répondu à des trucs dont on avait parlé avant. J'arrive pas à trouver un moment où j'aurais dû me dire qu'il y avait un problème."
    noam inquiet "Et si on avait pas ouvert la porte ?"
    lysa neutre "On l'aurait jamais su."
    pause 0.7
    "Je regarde Lysa. Je me demande si elle a toujours tenu sa tablette de cette façon. Je me sens complètement con."
    lysa inquiet "Qu'est-ce qu'il y a ?"
    noam fatigue "Rien. J'ai pas dormi."
    lysa raison "Viens manger un truc. T'as pas pris de petit-déjeuner."
    $ hideGroup()
    $ current_period = "Soir"
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    $ showGroup([("elen", "triste", 0.23), ("sael", "fatigue", 0.49), ("noam", "inquiet", 0.75)])
    "Sael a pris un plateau. Elen hésite à s'asseoir, puis lui demande si la place est libre."
    sael neutre "Oui."
    elen fatigue "Je sais que ça change rien. Mais je suis désolée."
    sael fatigue "Je sais, Elen."
    elen triste "Je voulais tellement savoir qui avait tué Tomas. Je pensais que si on trouvait la personne, j'arriverais à arrêter d'y penser."
    sael raison "Moi aussi, je voulais le savoir."
    "Elen commence à pleurer. Sael lui tend une serviette sans rien ajouter."
    noam fatigue "Je vais transmettre les documents. Les originaux et la rectification du verdict."
    sael raison "Fais-le. Mais ne dis pas que tu as établi toute la vérité. On ne sait toujours pas qui était dans cette salle avec nous."
    elen inquiet "Tu veux que je t'aide à préparer les affaires de Tomas ?"
    sael fatigue "Oui. Après le repas."
    "Elles se remettent à manger. Je ne leur demande rien."
    $ hideGroup()
    jump _29_0_1_1_0_1_TOMAS_END_DAY

# J29 A : crise jouable en trois visites, sans timer ni nouvelle bifurcation de fin.
label _29_0_1_1_0_1_TOMAS_ASSAULT:
    hide screen kd_tomas_search_hint
    $ kd_tomas_crisis_checked = []
    $ kd_tomas_pressure = 1
    $ kd_tomas_all_evacuated = False
    $ kd_tomas_release = False
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    play music audio.music_anxiety fadein 0.5 fadeout 0.7 volume 1.0 if_changed
    $ showGroup([("kael", "fatigue", 0.22), ("elias", "neutre", 0.49), ("noam", "neutre", 0.77)])
    elias raison "J'ai récupéré l'accès à une partie de l'observation ce matin. Kami a laissé les consoles en lecture seule."
    kael reflexion "Enfin. Je vais aller voir ça."
    noam fatigue "T'as mangé au moins ?"
    kael neutre "Je prends ça avec moi."
    elias agace "Non, tu vas encore laisser ton café sur la console. Bois-le ici."
    "Kael lève sa tasse. Un bruit sourd traverse le plafond et le verre d'Elias tombe sur la table."
    play sound "audio/sfx_thud.mp3"
    with hpunch
    kael surpris "Qu'est-ce que c'était ?"
    pause 0.6
    play sound "audio/sfx_kami_alert.wav"
    $ hideGroup()
    scene bg_diffusion_colere at adaptive_fullscreen with dissolve
    show screen kami_broadcast_ui
    kami "Un incident extérieur est en cours. Les déplacements dans les zones proches des hublots sont provisoirement déconseillés."
    hide screen kami_broadcast_ui
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    $ showGroup([("kael", "inquiet", 0.22), ("elias", "surpris", 0.49), ("noam", "inquiet", 0.77)])
    kael raison "Elias, viens avec moi. Noam, reste ici."
    noam inquiet "Attends, je viens aussi."
    elias inquiet "On devrait peut-être écouter Kami pour une fois..."
    kael raison "Je veux savoir ce qui se passe. On regardera les consoles, pas les hublots."
    $ hideGroup()
    scene bg_observation at adaptive_fullscreen with dissolve
    play music kd_ost("music_panic", "music_fear") fadein 0.4 fadeout 0.7 volume 1.0 if_changed
    $ showGroup([("kael", "inquiet", 0.24), ("elias", "surpris", 0.49), ("noam", "inquiet", 0.77)])
    "Les moniteurs affichent plusieurs contacts extérieurs. Certains disparaissent au moment où Kael essaie de les sélectionner."
    elias surpris "C'est des vaisseaux ?"
    kael raison "Il y en a plusieurs. Je ne peux pas identifier leurs trajectoires, les relevés sont incomplets."
    noam inquiet "Mais ils viennent vers nous ?"
    "Une lumière traverse le hublot. Je ferme les yeux par réflexe."
    play sound "audio/sfx_laser_canon.mp3"
    with hpunch
    $ hideGroup()
    scene bg_diffusion_colere at adaptive_fullscreen with dissolve
    show screen kami_broadcast_ui
    kami "Intrusion extérieure. Éloignez-vous immédiatement des hublots. Mes installations orbitales prennent en charge l'interception."
    $ bc_show("kael", "inquiet")
    kael raison "Kami, il y a des appareils dans notre secteur. Ils essaient de nous joindre ?"
    $ bc_hide()
    kami "Vous n'avez pas à intervenir. Quittez la salle."
    hide screen kami_broadcast_ui
    scene bg_observation at adaptive_fullscreen with dissolve
    show screen kd_tomas_alarm_overlay
    play sound "audio/sfx_static.mp3"
    $ showGroup([("kael", "inquiet", 0.24), ("elias", "surpris", 0.49), ("noam", "inquiet", 0.77)])
    "Sur l'écran, les appareils se confondent avec d'immenses zones d'interférence. Kami tire depuis d'autres installations orbitales. Les contacts continuent d'approcher."
    elias peur "Ils arrivent toujours !"
    kael colere "Noam, Elias, on sort !"
    call impact_fx("hard", direction="left") from _call_kdtomas_endpolish_10
    with vpunch
    "La secousse me fait perdre l'équilibre. Kael me retient par le bras."
    $ hideGroup()
    scene couloir_maintenance at adaptive_fullscreen with dissolve
    play sound "audio/sfx_metal_creak.mp3"
    "Les portes de sécurité se ferment les unes après les autres. La tablette affiche un avertissement de pression dans une section voisine."
    $ showGroup([("kael", "inquiet", 0.35), ("noam", "inquiet", 0.70)])
    kael raison "Ne retourne pas dans l'observation. Je vais vérifier où sont les autres."
    noam inquiet "Je viens avec toi."
    kael colere "Non, il faut qu'on se répartisse pour les retrouver. Je vais appeler Julian. Essaie de joindre Iris, Lysa et Sael. On se retrouve quand on aura tout le monde."
    noam raison "OK. Tu me préviens si les portes se ferment."
    "Kael repart. Je ne sais pas où Elias est passé ; sa tablette indique qu'il a rejoint la cafétéria."
    $ hideGroup()
    $ current_period = "Après-midi"
    $ kd_tomas_pressure = 2
    "J'ouvre le dernier état des salles que ma tablette a réussi à recevoir. Certaines informations sont déjà périmées."
    while len(kd_tomas_crisis_checked) < 3:
        call screen kd_tomas_emergency_map(kd_tomas_crisis_checked)
        if _return == "medical" and "medical" not in kd_tomas_crisis_checked:
            call kd_tomas_crisis_medical from _call_kdtomas_endpolish_11
            $ kd_tomas_crisis_checked = kd_tomas_crisis_checked + ["medical"]
        elif _return == "common" and "common" not in kd_tomas_crisis_checked:
            call kd_tomas_crisis_common from _call_kdtomas_endpolish_12
            $ kd_tomas_crisis_checked = kd_tomas_crisis_checked + ["common"]
        elif _return == "cafeteria" and "cafeteria" not in kd_tomas_crisis_checked:
            call kd_tomas_crisis_cafeteria from _call_kdtomas_endpolish_13
            $ kd_tomas_crisis_checked = kd_tomas_crisis_checked + ["cafeteria"]
    call screen kd_tomas_emergency_map(kd_tomas_crisis_checked)
    $ kd_tomas_pressure = 3
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    play sound "audio/sfx_metal_creak.mp3"
    "Des voix inconnues résonnent à l'autre bout du couloir. Deux personnes armées demandent aux représentants de se diriger vers le secteur encore accessible. Je n'arrive pas à voir leurs visages."
    "???" "Ne restez pas ici. On va vous faire sortir."
    "Quelqu'un crie plus loin. Je recule quand une des silhouettes se tourne vers moi."
    $ showGroup([("julian", "colere", 0.20), ("elen", "peur", 0.47), ("noam", "inquiet", 0.76)])
    julian colere "Noam ! Viens !"
    elen peur "Ils veulent nous emmener. Iris a essayé de leur demander où, mais ils répondent pas."
    noam inquiet "Et Kael ?"
    julian determine "Il est avec Elias. Je sais pas combien de temps on pourra rester là. Les portes ont commencé à se fermer dans les dortoirs."
    "Un coup résonne derrière la porte de la chambre de Kael."
    nyra "Noam ? Ouvre-moi !"
    elen surpris "Non..."
    "Elle recule. Julian regarde la porte, puis le couloir."
    nyra "Je sais ce qui se passe. Si tu m'ouvres, je peux faire en sorte qu'on sorte tous d'ici."
    noam inquiet "Comment ça, tu sais ce qui se passe ?"
    nyra "On n'a pas le temps. Ouvre la porte."
    julian agace "Qu'est-ce qu'on fait ?"
    elen colere "On la laisse là !"
    noam inquiet "Elen, si la station lâche, elle va mourir."
    elen colere "Elle a tué Tomas ! C'est elle qui l'a dit ! Vous étiez là !"
    call reactions([("elen", "colere"), ("julian", "inquiet"), ("noam", "inquiet")]) from _call_kdtomas_endpolish_14
    nyra "Elen, je t'entends. Je ne vais pas te demander de me pardonner. Mais il faut qu'on parte."
    elen colere "Tais-toi !"
    "Julian prend Elen par le bras. Elle le repousse."
    julian determine "Noam, Kael nous a laissé l'autorisation de secours pour la chambre. Je dois rejoindre Iris. Je peux pas rester ici."
    elen peur "Noam, s'il te plaît..."
    "Une nouvelle alarme retentit. La tablette perd le dernier état des salles."
    play sound "audio/sfx_kami_alert.wav"
    with vpunch
    jump _29_0_1_1_0_1_TOMAS_RELEASE_CHOICE

label kd_tomas_crisis_medical:
    scene infirmerie2 at adaptive_fullscreen with dissolve
    play sound "audio/sfx_metal_clank.mp3"
    $ showGroup([("iris", "inquiet", 0.22), ("elen", "peur", 0.48), ("noam", "inquiet", 0.76)])
    iris colere "Noam, prends ce sac. Non, pas celui-là, celui qui est ouvert."
    noam inquiet "Qu'est-ce qu'il y a dedans ?"
    iris raison "De quoi m'occuper des blessés. Je ne vais pas prendre toute l'infirmerie. Elen, tu peux marcher ?"
    elen inquiet "Oui, mais... Tomas. On ne va pas le laisser ici ?"
    "Iris s'arrête. Elle regarde la porte de la pièce où ses affaires ont été rassemblées."
    iris fatigue "Je vais demander à Kael si on peut le déplacer sans mettre quelqu'un en danger. Je te promets pas qu'on pourra."
    elen peur "Il était censé rentrer avec nous."
    noam inquiet "Elen, viens. On va retrouver les autres."
    call impact_fx("light", direction="right") from _call_kdtomas_endpolish_15
    iris colere "Éloignez-vous du meuble ! Noam, aide-la."
    "Elen laisse son sac tomber et je le ramasse. Iris nous fait sortir."
    $ hideGroup()
    scene couloir_dortoir at adaptive_fullscreen with dissolve
    $ showGroup([("iris", "inquiet", 0.35), ("noam", "inquiet", 0.70)])
    iris raison "Je prends Elen avec moi. Retrouve les autres et ne retourne pas dans les secteurs fermés."
    noam raison "D'accord. Je vous rejoins."
    $ hideGroup()
    return

label kd_tomas_crisis_common:
    scene bg_repos at adaptive_fullscreen with dissolve
    $ showGroup([("ryn", "colere", 0.21), ("sael", "inquiet", 0.48), ("noam", "inquiet", 0.76)])
    ryn colere "Putain, Noam, tu sais ce qui se passe ?"
    noam inquiet "Il y a des vaisseaux dehors. Kami essaie de les arrêter. Elle nous a dit de quitter les salles proches des hublots."
    sael raison "Ryn, j'ai besoin que tu te calmes. Donne-moi la tablette."
    ryn agace "Elle capte plus rien !"
    sael raison "Je vois bien. Donne-la-moi quand même."
    "Sael lit l'alerte enregistrée avant la coupure. Ryn se relève quand une vibration fait trembler le sol."
    play sound "audio/sfx_metal_creak.mp3"
    with hpunch
    ryn inquiet "Sael, on bouge."
    sael raison "Oui. Noam, tu as vu Iris ?"
    if "medical" in kd_tomas_crisis_checked:
        noam raison "Elle est avec Elen, elles sont sorties de l'infirmerie."
    else:
        noam inquiet "Pas encore. Je vais essayer de la retrouver."
    sael raison "Je vais rejoindre les dortoirs avec Ryn. Je lui ai dit de ne pas courir tout seul, mais il faut le lui répéter."
    ryn colere "Je suis là, putain !"
    "Ils partent ensemble. Sael me fait signe de ne pas rester dans la salle."
    $ hideGroup()
    return

label kd_tomas_crisis_cafeteria:
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    $ showGroup([("elias", "inquiet", 0.13), ("mara", "agace", 0.36), ("lysa", "inquiet", 0.60), ("noam", "inquiet", 0.84)])
    "Une partie des plateaux est tombée au sol. Elias est accroupi derrière le comptoir avec Mara."
    noam inquiet "Elias ! Je te cherchais !"
    elias peur "Je voulais sortir par l'autre côté. La porte s'est fermée."
    mara colere "Et depuis, il essaie de récupérer ses outils. Elias, laisse-les là."
    elias inquiet "J'en ai peut-être besoin pour les portes !"
    lysa raison "Si on se fait écraser ici, tes outils vont pas servir à grand-chose."
    noam raison "Kael cherche les autres. Vous pouvez rejoindre les dortoirs ?"
    mara raison "Oui. Viens, Elias."
    "Un fracas nous fait tous nous baisser. Lysa me prend le poignet."
    play sound "audio/sfx_metal_clank.mp3"
    call impact_fx("hard", direction="right") from _call_kdtomas_endpolish_16
    lysa inquiet "Noam, t'es blessé ?"
    noam fatigue "Non. Je crois pas."
    mara colere "On se casse. Maintenant."
    "Elias abandonne sa caisse. Mara le tire vers la sortie, puis attend Lysa."
    lysa raison "On se rejoint là-bas. Et arrête de courir sans regarder où tu vas."
    $ hideGroup()
    return

label _29_0_1_1_0_1_TOMAS_RELEASE_CHOICE:
    $ kd_ending_checkpoint("j29_release")
    menu (screen="critical_choice", noam_expr="hesitation"):
        "Elen, désolé. Je ne peux pas la laisser mourir ici.":
            $ unlock_succes("succes068")
            $ kd_tomas_release = True
            $ roadmap_unlock("critical_choice_tomas_release")
            $ roadmap_complete("critical_choice_tomas_release")
            elen colere "Noam !"
            noam inquiet "Je vais pas la laisser enfermée alors que tout est en train de lâcher."
            "Je fais valider l'ouverture de secours. Elen détourne le visage quand Nyra sort."
            $ showGroup([("nyra", "neutre", 0.18), ("elen", "peur", 0.48), ("noam", "inquiet", 0.78)])
            nyra raison "Merci. On va récupérer tout le monde."
            elen colere "Ne me parle pas !"
            nyra neutre "D'accord."
            "Nyra ne cherche pas à la toucher. Elle nous demande seulement de rester ensemble."
        "Non, Nyra. On trouvera un autre moyen de sortir.":
            $ kd_tomas_release = False
            $ roadmap_unlock("critical_choice_tomas_release")
            $ roadmap_complete("critical_choice_tomas_release")
            noam inquiet "Je vais trouver Kael. On va organiser l'évacuation, mais je ne te libérerai pas sur ta seule parole."
            nyra colere "Noam, attends ! Tu ne comprends pas ce qui se passe !"
            elen peur "Viens, s'il te plaît."
            "Je m'éloigne avec Elen. Derrière nous, Nyra frappe encore à la porte."
    $ hideGroup()
    $ current_period = "Soir"
    scene bg_sas at adaptive_fullscreen with dissolve
    "Les assaillants ont rassemblé les représentants. Ils répètent que le Conclave risque de devenir inhabitable et que nous devons embarquer."
    $ showGroup([("iris", "inquiet", 0.10), ("elen", "peur", 0.30), ("julian", "agace", 0.50), ("kael", "inquiet", 0.70), ("noam", "inquiet", 0.90)])
    iris colere "Vous nous emmenez où ?!"
    "???" "À bord. On vous expliquera après."
    kael inquiet "Noam, j'ai vu l'état des relevés. Je ne crois pas qu'on puisse attendre notre navette."
    julian colere "Il manque des gens ! Elias ? Mara ?"
    "???" "Ils sont déjà pris en charge. On a votre liste."
    julian determine "Je veux vérifier moi-même."
    "???" "Vous pourrez vérifier dès que vous serez en sécurité."
    if kd_tomas_release:
        "Nyra se trouve avec ceux qui organisent l'évacuation. Je l'entends demander qu'on vérifie la liste une nouvelle fois. Personne ne lui demande qui elle est."
    else:
        "Deux personnes arrivent avec Nyra. Elles lui parlent à voix basse. Elle me regarde un instant avant de se détourner."
    iris fatigue "Elen, reste près de moi."
    elen peur "Et Tomas ?"
    "Iris lui tient la main. Je ne l'entends pas répondre à cause de l'alarme."
    "???" "Il faut embarquer. Les autres sont déjà à bord."
    play sound "audio/sfx_kami_alert.wav"
    with vpunch
    elen peur "Noam !"
    "Je tends la main vers elle. Une secousse nous projette au sol. Je sens un choc contre ma tête."
    $ hideGroup()
    call impact_fx("hard", direction="left") from _call_kdtomas_endpolish_17
    hide screen kd_tomas_alarm_overlay
    stop music fadeout 0.3
    stop sound fadeout 0.2
    scene black with fade
    pause 1.0
    # Tous les représentants encore vivants sont récupérés ; le transfert est hors champ.
    $ kd_tomas_all_evacuated = True
    $ kd_tomas_transport = "pirate" if kd_tomas_release else "keyper"
    jump _29_0_1_1_0_1_TOMAS_END_DAY

label _29_0_1_1_0_1_TOMAS_END_DAY:
    hide screen kd_tomas_alarm_overlay
    hide screen kd_tomas_search_hint
    $ current_period = "Nuit"
    $ roadmap_complete("day_tomas_nyra_29" if kd_tomas_verdict == "nyra" else "day_29_0_1_1_0_1")
    # Le réveil du J30 A suit une perte de connaissance, pas une nuit de sommeil.
    call end_day("30", sleeping=True) from _call_kdtomas_27
    jump _30_0_1_1_0_1_REVEIL

label _30_0_1_1_0_1_TOMAS_NEW:
    $ current_day = 30
    $ day_id = 30
    $ current_period = "Matin"
    $ roadmap_set_current("day_tomas_nyra_30" if kd_tomas_verdict == "nyra" else "day_30_0_1_1_0_1")
    hide screen kd_tomas_alarm_overlay
    hide screen kd_tomas_search_hint
    if kd_tomas_verdict == "nyra":
        if kd_tomas_release:
            jump _30_0_1_1_0_1_PRINCESSE_NEW
        jump _30_0_1_1_0_1_KEYPER_NEW
    jump _30_0_1_1_0_1_BOUC_NEW

label _30_0_1_1_0_1_BOUC_NEW:
    $ kd_ending_checkpoint("replay_bouc")
    $ kd_tomas_verdict = "sael"
    $ kd_tomas_b_reopened = True
    $ kd_tomas_transport = ""
    scene bg_chambre at adaptive_fullscreen with dissolve
    play music audio.music_sadness fadein 0.8 fadeout 0.7 volume 1.0 if_changed
    "Je vérifie mes affaires une dernière fois. Le dossier de Tomas est prêt à être transmis. J'y ai ajouté une rectification du verdict et les documents originaux."
    "J'hésite avant de fermer la tablette. La note sur Nyra est toujours ouverte. Je la range dans mon sac."
    scene bg_cafeteria at adaptive_fullscreen with dissolve
    $ showGroup([("sael", "fatigue", 0.22), ("ryn", "neutre", 0.45), ("noam", "inquiet", 0.75)])
    sael raison "Iris a demandé que les deux corps soient rapatriés. Elle a besoin d'aide pour les documents."
    noam neutre "Je peux m'en occuper. J'ai déjà préparé la rectification."
    sael reflexion "Je voudrais une copie avant qu'on parte. Je n'ai pas envie d'arriver sur Terre et de découvrir que quelqu'un a conservé l'ancien compte rendu sans la suite."
    noam raison "Oui. Je te l'envoie."
    "Je lui transmets le dossier. Elle le vérifie pendant que Ryn finit de manger."
    ryn fatigue "T'as pas besoin de le lire maintenant, Sael. On va être en retard."
    sael raison "Ça va prendre deux minutes."
    "Ryn se lève pour récupérer son sac. Je l'aide à rapprocher la chaise, mais il la prend sans me regarder."
    $ hideGroup()
    scene bg_observation at adaptive_fullscreen with dissolve
    $ showGroup([("lysa", "neutre", 0.35), ("noam", "fatigue", 0.70)])
    lysa fatigue "Je me doutais que tu viendrais ici."
    noam neutre "Je voulais vérifier un truc."
    lysa reflexion "Quoi ?"
    noam inquiet "Hier... enfin, avant-hier, elle était assise là. Je crois que c'était de ce côté."
    "Je désigne la place où Nyra s'était installée. Lysa regarde la chaise."
    lysa fatigue "Tu vas pas trouver quelqu'un en regardant son fauteuil, Noam."
    noam fatigue "Je sais. J'arrive pas à m'en empêcher."
    lysa raison "On doit partir. Si tu veux, on s'assoit ensemble dans la navette."
    noam neutre "Ouais. Je veux bien."
    "Elle me prend mon sac avant que j'aie le temps de protester. On quitte la salle."
    $ hideGroup()
    scene bg_sas at adaptive_fullscreen with dissolve
    $ showGroup([("julian", "fatigue", 0.12), ("elen", "triste", 0.31), ("lysa", "inquiet", 0.50), ("iris", "fatigue", 0.69), ("noam", "fatigue", 0.88)])
    julian determine "On vérifie les noms avant de monter. Ryn et Sael sont déjà là. Kael et Elias vont arriver."
    elen inquiet "Les affaires de Tomas sont dans la caisse ?"
    iris raison "Oui. Ses documents aussi. J'ai demandé qu'on nous donne un reçu au départ."
    "Elen serre la tasse de Tomas contre elle. Julian fait semblant de ne pas la voir."
    julian fatigue "Tout le monde est là. On peut y aller."
    "Je regarde les visages. Je m'arrête sur Elen, puis Lysa. Je me rends compte que je cherche quelque chose qui ne devrait pas être visible."
    lysa inquiet "Quoi ?"
    noam fatigue "Rien. Désolé."
    $ hideGroup()
    scene bg_navette at adaptive_fullscreen with dissolve
    "Lysa est installée de l'autre côté du couloir. Iris vient s'asseoir près de moi et me tend une bouteille."
    $ showGroup([("iris", "fatigue", 0.35), ("noam", "inquiet", 0.70)])
    iris neutre "T'as pas dormi, hein ?"
    noam fatigue "Non. Je dormirai quand on sera arrivés."
    iris raison "Tu peux essayer maintenant. Je te réveillerai quand on arrivera."
    "Elle me sourit. Je la regarde quelques secondes."
    noam inquiet "Iris ?"
    iris reflexion "Quoi ?"
    "J'ai envie de lui demander quelque chose qu'elle seule pourrait savoir. Je ne trouve même pas quelle question poser."
    noam fatigue "Non... Rien."
    "Je prends la bouteille. Le bruit de la navette couvre les conversations. Je garde les yeux ouverts."
    $ hideGroup()
    $ kd_tomas_ending = "bouc"
    $ roadmap_complete("ending_tomas_bouc")
    call _30_0_1_1_0_1_TOMAS_FINISH("Le Bouc émissaire", "ENDING ALT B // JOUR 30", ending_id="bouc") from _call_kdtomas_28
    return

label _30_0_1_1_0_1_PRINCESSE_NEW:
    $ kd_ending_checkpoint("replay_princesse")
    $ kd_tomas_verdict = "nyra"
    $ kd_tomas_release = True
    scene black
    play music audio.music_anxiety fadein 0.8 fadeout 0.7 volume 1.0 if_changed
    "Je reprends connaissance en entendant des voix inconnues. J'ai la tête qui tourne et quelqu'un m'empêche de me relever."
    scene bg_navette at adaptive_fullscreen with dissolve
    $ blink()
    "Ce n'est pas notre navette. Des hommes et des femmes armés se tiennent un peu plus loin. Une femme en uniforme me demande de rester assis."
    "???" "Vous avez pris un coup à la tête. Attendez qu'on vienne vous voir."
    noam "Où sont mes amis ?!"
    "???" "À bord. Ne vous levez pas, vous allez tomber."
    "Je reconnais la voix d'Iris à quelques mètres de moi."
    $ showGroup([("iris", "fatigue", 0.22), ("kael", "inquiet", 0.48), ("noam", "inquiet", 0.76)])
    iris raison "Noam ! Assieds-toi. Tu m'entends correctement ?"
    noam surpris "Iris ?! Elen est où ?"
    kael raison "Elle est dans la pièce à côté avec Julian. Les autres sont là aussi. J'ai vérifié."
    iris agace "Tu vas arrêter de te lever alors que je te parle ? J'ai passé des heures à essayer de retrouver tout le monde !"
    "Elle vérifie mes yeux. Je lui attrape le bras."
    noam inquiet "Mais on est où ? C'est qui, ces gens ?"
    kael reflexion "Je sais pas. Ils nous ont fait monter à bord après la dernière secousse. Ils nous ont donné de quoi soigner les blessés."
    "Un membre d'équipage passe devant nous avec des médicaments. Iris lui demande de les poser près d'elle."
    "???" "Princesse ! Il est réveillé."
    $ hideGroup()
    pause 0.5
    $ showGroup([("nyra", "neutre", 0.35), ("noam", "inquiet", 0.70)])
    nyra raison "Laissez-nous un instant."
    "Les conversations s'arrêtent. Deux personnes quittent la pièce sans discuter."
    noam surpris "Nyra... C'est toi qui commandes ces gens ?"
    nyra neutre "Oui."
    noam inquiet "C'était toi qu'ils venaient chercher ?"
    nyra raison "J'étais censée les rejoindre hier. Quand je ne suis pas arrivée, ils ont décidé d'intervenir."
    noam colere "Ils ont failli détruire le Conclave ! On a failli crever !"
    nyra fatigue "Je sais. Ils n'avaient pas prévu que la situation dégénère à ce point."
    noam inquiet "Et Kami ?"
    nyra raison "Le Conclave n'est plus en état de vous accueillir. Je n'ai pas de nouvelles fiables des installations de Kami."
    "La porte s'ouvre. Elen entre avec Julian. Elle s'arrête quand elle voit Nyra."
    $ showGroup([("nyra", "neutre", 0.10), ("elen", "triste", 0.34), ("julian", "fatigue", 0.58), ("noam", "inquiet", 0.83)])
    elen colere "Tu savais qu'ils venaient pour toi ?"
    nyra raison "Oui."
    elen colere "Tout ça à cause de toi. Tomas, le procès, la station... Et maintenant on est sur ton vaisseau !"
    julian inquiet "Elen..."
    elen colere "Non, Julian. Je veux savoir ce qu'elle va faire de nous."
    nyra raison "Vous êtes libres de rentrer sur Terre. Tous les représentants vivants ont été évacués. On a déjà demandé qu'un transport soit préparé pour vous."
    elen triste "Et Tomas ?"
    pause 0.5
    nyra fatigue "Je vais faire vérifier ce qui a pu être récupéré. Je ne te promettrai pas quelque chose que je ne peux pas tenir."
    "Elen secoue la tête. Julian reste à côté d'elle."
    elen determine "Je veux plus te voir."
    nyra neutre "D'accord."
    "Elle fait signe à un membre d'équipage de les raccompagner. Elen ne me regarde pas en sortant."
    $ showGroup([("nyra", "neutre", 0.35), ("noam", "inquiet", 0.70)])
    noam fatigue "Donc on peut partir ? Même après tout ce qui s'est passé ?"
    nyra raison "Oui. Je t'ai demandé de m'ouvrir et tu l'as fait. Je ne vais pas vous retenir."
    noam inquiet "Et toi ?"
    nyra neutre "J'ai des choses à faire."
    "???" "Princesse, on attend vos ordres."
    nyra raison "J'arrive."
    "Elle quitte la pièce. J'entends Iris appeler mon nom derrière moi."
    $ hideGroup()
    $ kd_tomas_all_evacuated = True
    $ kd_tomas_transport = "pirate"
    $ kd_tomas_ending = "princesse"
    $ j30a_pirate_reveal = True
    $ j30a_nyra_escaped = True
    $ roadmap_complete("ending_tomas_princesse")
    call _30_0_1_1_0_1_TOMAS_FINISH("Princesse", "ENDING ALT A1 // JOUR 30", ending_id="princesse") from _call_kdtomas_29
    return

label _30_0_1_1_0_1_KEYPER_NEW:
    $ kd_ending_checkpoint("replay_keyper")
    $ kd_tomas_verdict = "nyra"
    $ kd_tomas_release = False
    # Canon auteur : Nyra a choisi de transférer TOUS les rescapés sur Keyper-II.
    # Elle veut les confronter aux conditions de vie des Éidons et les contraindre
    # à participer à leur libération. Le joueur ne reçoit pas cette explication.
    scene black
    play sound "audio/sfx_normal_breath.mp3"
    "Quelqu'un me touche l'épaule. J'essaie de me retourner, mais je n'arrive pas à retrouver la position du lit."
    "???" "Noam ? Tu m'entends ?"
    pause 0.7
    # Le décor de production existant est réemployé sans nouvelle illustration.
    scene bg_laboratoire at adaptive_fullscreen with dissolve
    $ blink()
    play music audio.music_despair fadein 0.7 fadeout 0.7 volume 1.0 if_changed
    "Le plafond n'a rien à voir avec celui du Conclave. Il y a des équipements que je ne reconnais pas et une lumière inhabituelle derrière les installations."
    "???" "Ne te relève pas trop vite. Attends."
    "Je reconnais la voix. Je ne comprends pas d'où elle vient."
    $ showGroup([("dg_noam", "inquiet", 0.35), ("noam", "inquiet", 0.70)])
    dg_noam inquiet "Doucement. Tu risques de tomber."
    noam surpris "Putain !"
    with hpunch
    "Je recule contre le bord du lit. Il a mon visage. Je lève une main devant moi, sans savoir ce que je compte faire."
    noam peur "T'es qui, toi ?! Qu'est-ce que tu me veux ?"
    dg_noam raison "Je vais t'expliquer. Les autres sont là aussi, ils sont en sécurité pour l'instant."
    noam colere "Non, attends... Où est-ce qu'on est ?!"
    $ close_up("dg_noam")
    dg_noam neutre "Sur Keyper."
    $ hideGroup()
    $ kd_tomas_all_evacuated = True
    $ kd_tomas_transport = "keyper"
    $ kd_tomas_ending = "keyper"
    $ roadmap_complete("ending_tomas_keyper")
    call _30_0_1_1_0_1_TOMAS_FINISH("Keyper", "ENDING ALT A2 // JOUR 30", ending_id="keyper") from _call_kdtomas_30
    return

label _30_0_1_1_0_1_TOMAS_FINISH(title, code, ending_id=None):
    hide screen kd_tomas_alarm_overlay
    hide screen kd_tomas_search_hint
    $ flashlight_off()
    $ exploration_libre_active = False
    $ exploration_libre_allowed_rooms = None
    $ roadmap_complete("day_tomas_nyra_30" if kd_tomas_verdict == "nyra" else "day_30_0_1_1_0_1")
    stop music fadeout 0.7
    scene black with fade
    if ending_id:
        $ kd_ending_record(ending_id)
    call screen kd_ending_reached(title, code, ending_id=ending_id)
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

label _27_0_1_1_0_1_REVEIL:
    if kd_tomas_verdict == "nyra":
        jump _27_0_1_1_0_1_A_ENTRY
    jump _27_0_1_1_0_1_B_ENTRY

label _28_0_1_1_0_1_REVEIL:
    if kd_tomas_verdict == "nyra":
        jump _28_0_1_1_0_1_A_ENTRY
    jump _28_0_1_1_0_1_B_ENTRY

label _29_0_1_1_0_1_REVEIL:
    if kd_tomas_verdict == "nyra":
        jump _29_0_1_1_0_1_A_ENTRY
    jump _29_0_1_1_0_1_B_ENTRY

label _30_0_1_1_0_1_REVEIL:
    if kd_tomas_verdict == "nyra":
        jump _30_0_1_1_0_1_A_ENTRY
    jump _30_0_1_1_0_1_B_ENTRY
