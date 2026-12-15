################################################################################
## Roadmap / Carte narrative - Kami's Desires
################################################################################

default roadmap_unlocked_nodes = []
default roadmap_discovered_nodes = []
default roadmap_completed_nodes = []
default roadmap_current_node = None
default roadmap_selected_node = None
default roadmap_selected_category = "all"
default roadmap_dev_mode = False
default roadmap_target_node_id = None
default roadmap_target_label = None
default persistent.kd_devoures_roadmap_states = {}

init -2 python:
    ROADMAP_CATEGORIES = [
        ("all", "Tous"),
        ("day", "Jours"),
        ("vote", "Votes"),
        ("route", "Routes"),
        ("scene", "Scènes importantes"),
        ("ending", "Fins"),
        ("debug", "Développement / Debug"),
    ]

    ROADMAP_NODES = [
        {
            "id": "day_0",
            "title": "Jour 0 — Sélection",
            "short": "J0",
            "label": "_0_CANON",
            "category": "day",
            "kind": "day",
            "x": 120,
            "y": 390,
            "summary": "Kami interrompt une réunion ordinaire et impose le Conclave orbital comme nouveau centre de décision.",
            "choice": "Acceptation forcée du protocole Kami's Desires.",
            "consequence": "Noam est extrait vers le Conclave.",
            "requires": [],
            "required_variables": {},
            "teleportable": True,
        },
        {
            "id": "day_1",
            "title": "Jour 1 — Réveil au Conclave",
            "short": "J1",
            "label": "_1_CANON",
            "category": "day",
            "kind": "day",
            "x": 500,
            "y": 390,
            "summary": "Les représentants découvrent le Conclave, ses salles et les règles d'unanimité imposées par Kami.",
            "choice": "Premiers repères, premières alliances, premières méfiances.",
            "consequence": "Le cycle des amendements est lancé.",
            "requires": ["day_0"],
            "required_variables": {},
            "teleportable": True,
        },
        {
            "id": "choice_day1_door",
            "title": "CRITICAL CHOICE — La porte verrouillée",
            "short": "CHOIX J1",
            "label": "_1_CHOICE",
            "category": "route",
            "kind": "divergence",
            "x": 650,
            "y": 650,
            "summary": "Noam doit décider s'il tente de forcer l'ouverture de la porte ou s'il préfère attendre les explications de Kami.",
            "choice": "Tenter d'ouvrir la porte ou rester assis et écouter.",
            "consequence": "Une tentative répétée d'ouverture entraîne la sanction du Conclave ; l'attente permet de poursuivre le jour 1.",
            "requires": ["day_1"],
            "required_variables": {"current_period": "Matin", "cafeteria_food_level": "high", "noam_has_juliette_drawing": True},
            "teleportable": True,
        },
        {
            "id": "ending_day1_asphyxia",
            "title": "FIN 01 — L'air vient à manquer",
            "short": "FIN 01",
            "label": "_1_CHOICE_FATAL_END",
            "category": "ending",
            "kind": "ending",
            "x": 960,
            "y": 790,
            "summary": "Noam tente d'ouvrir la porte du Conclave et provoque une sanction automatique. Sa première journée s'achève brutalement.",
            "choice": "Tenter d'ouvrir la porte.",
            "consequence": "Fin prématurée : l'air vient à manquer.",
            "requires": ["choice_day1_door"],
            "required_variables": {},
            "teleportable": False,
        },
        {
            "id": "day_2",
            "title": "Jour 2 — Installation",
            "short": "J2",
            "label": "_2_CANON",
            "category": "day",
            "kind": "day",
            "x": 880,
            "y": 390,
            "summary": "Le premier amendement sur le commerce interdistrict est annoncé. Les intérêts de chaque district remontent.",
            "choice": "Observer les positions avant le premier vote.",
            "consequence": "Le débat sur le commerce devient inévitable.",
            "requires": ["choice_day1_door"],
            "required_variables": {},
            "teleportable": True,
        },
        {
            "id": "day_3",
            "title": "Jour 3 — Premier débat",
            "short": "J3",
            "label": "_3_CANON",
            "category": "day",
            "kind": "day",
            "x": 1260,
            "y": 390,
            "summary": "Le Conclave approche du vote sur le commerce. Les tensions politiques deviennent impossibles à cacher.",
            "choice": "Soutien, opposition ou prudence face à l'amendement.",
            "consequence": "Le vote peut ouvrir une nouvelle route ou maintenir le statu quo.",
            "requires": ["day_2"],
            "required_variables": {},
            "teleportable": True,
        },
        {
            "id": "debate_phase_1",
            "title": "Débat — Texte fragmenté",
            "short": "Débat I",
            "label": "_3_DEBAT1_PHASE1",
            "category": "scene",
            "kind": "scene",
            "x": 1620,
            "y": 245,
            "summary": "L'amendement est présenté sous une forme instable. Les représentants tentent de reconstituer le sens politique du texte.",
            "choice": "Identifier les arguments utiles au vote.",
            "consequence": "Le rapport de forces se précise.",
            "requires": ["day_3"],
            "teleportable": True,
        },
        {
            "id": "vote_commerce",
            "title": "Vote — Commerce libre",
            "short": "Vote",
            "label": "vote_phase3_final",
            "category": "vote",
            "kind": "vote",
            "x": 1980,
            "y": 390,
            "summary": "Le Conclave vote sur l'autorisation du commerce, du transport et du stockage des marchandises.",
            "choice": "Voter pour, voter contre, ou laisser l'abstention agir.",
            "consequence": "Le résultat divise la chronologie en deux routes.",
            "requires": ["debate_phase_1"],
            "required_variables": {
                "vote_phase3_player_choice": None,
                "vote_phase3_time_left": 10,
            },
            "teleportable": True,
        },
        {
            "id": "route_trade_rejected",
            "title": "Route — Statu quo",
            "short": "NON",
            "label": "_3_VOTE_CONTRE",
            "category": "route",
            "kind": "route",
            "x": 2360,
            "y": 220,
            "summary": "Le commerce échoue. Le Conclave conserve l'ordre existant, mais la frustration politique s'accumule.",
            "choice": "Refus ou blocage de l'amendement commerce.",
            "consequence": "Jour 4 suit la route de l'échec du vote.",
            "requires": ["vote_commerce"],
            "required_variables": {"vote1": "NON"},
            "teleportable": True,
        },
        {
            "id": "route_trade_accepted",
            "title": "Route — Commerce adopté",
            "short": "OUI",
            "label": "_3_VOTE_POUR",
            "category": "route",
            "kind": "route",
            "x": 2360,
            "y": 560,
            "summary": "Le commerce est adopté. Nexus et Orbite s'organisent, tandis que Limen vacille.",
            "choice": "Adoption de l'amendement commerce.",
            "consequence": "Jour 4 suit la route du commerce ouvert.",
            "requires": ["vote_commerce"],
            "required_variables": {"vote1": "OUI"},
            "teleportable": True,
        },
        {
            "id": "day_4_statu_quo",
            "title": "Jour 4 — Conséquences",
            "short": "J4",
            "label": "_4_0_REVEIL_CHAMBRE",
            "category": "day",
            "kind": "day",
            "x": 2740,
            "y": 220,
            "summary": "Après l'échec du commerce, Kami annonce le vote sur la libre circulation. Sael cristallise l'opposition.",
            "choice": "Préparer le vote malgré l'échec précédent.",
            "consequence": "La route se durcit autour du refus et du regret.",
            "requires": ["route_trade_rejected"],
            "required_variables": {"vote1": "NON"},
            "teleportable": True,
        },
        {
            "id": "day_4_trade",
            "title": "Jour 4 — Conséquences",
            "short": "J4",
            "label": "_4_1_REVEIL_CHAMBRE",
            "category": "day",
            "kind": "day",
            "x": 2740,
            "y": 560,
            "summary": "Après l'adoption du commerce, le Conclave découvre déjà les effets politiques de sa décision.",
            "choice": "Gérer les fractures ouvertes par l'amendement.",
            "consequence": "Une fête improvisée masque mal la tension.",
            "requires": ["route_trade_accepted"],
            "required_variables": {"vote1": "OUI"},
            "teleportable": True,
        },
        {
            "id": "day_5_statu_quo",
            "title": "Jour 5 — Fractures internes",
            "short": "J5",
            "label": "_5_0_REVEIL_CHAMBRE",
            "category": "day",
            "kind": "day",
            "x": 3120,
            "y": 220,
            "summary": "Noam observe les oppositions à la libre circulation et choisit comment agir face aux tensions.",
            "choice": "Confronter Julian ou suivre Elias vers l'observation.",
            "consequence": "Le Conclave entre dans une phase plus instable.",
            "requires": ["day_4_statu_quo"],
            "required_variables": {"vote1": "NON"},
            "teleportable": True,
        },
        {
            "id": "day_5_trade",
            "title": "Jour 5 — Fractures internes",
            "short": "J5",
            "label": "_5_1_REVEIL_CHAMBRE",
            "category": "day",
            "kind": "day",
            "x": 3120,
            "y": 560,
            "summary": "Une alerte venue d'Orbite fragilise Kael. Une note anonyme rappelle que les absents ne comptent pas.",
            "choice": "Soutenir Kael, enquêter ou s'en remettre au règlement.",
            "consequence": "La route du commerce ouvre une pression plus institutionnelle.",
            "requires": ["day_4_trade"],
            "required_variables": {"vote1": "OUI"},
            "teleportable": True,
        },
        {
            "id": "split_day_5",
            "title": "CRITICAL CHOICE — Julian ou Elias",
            "short": "CHOIX",
            "label": "_5_0_CRITICAL_CHOICE",
            "category": "scene",
            "kind": "divergence",
            "x": 3500,
            "y": 220,
            "summary": "Noam choisit entre rejoindre Julian et enquêter avec Elias dans la salle d'observation.",
            "choice": "Aller voir Julian ou accompagner Elias.",
            "consequence": "Deux branches narratives distinctes prennent naissance.",
            "requires": ["day_5_statu_quo"],
            "required_variables": {"vote1": "NON"},
            "teleportable": True,
        },
        {
            "id": "day_5_choice_julian",
            "title": "Divergence — Mise en scène",
            "short": "Julian",
            "label": "_5_0_0_JULIAN",
            "category": "scene",
            "kind": "divergence",
            "x": 3880,
            "y": 95,
            "summary": "Noam confronte Julian sur sa manière de transformer le vote en théâtre politique.",
            "choice": "Affronter la stratégie de Julian.",
            "consequence": "Le soupçon de manipulation reste actif.",
            "requires": ["split_day_5"],
            "teleportable": True,
        },
        {
            "id": "day_5_choice_observation",
            "title": "Divergence — Incident observation",
            "short": "Elias",
            "label": "_5_0_1_OBSERVATION",
            "category": "scene",
            "kind": "divergence",
            "x": 3880,
            "y": 345,
            "summary": "Noam accompagne Elias. Un incident endommage une console et laisse une trace technique inquiétante.",
            "choice": "Suivre Elias plutôt que Julian.",
            "consequence": "La surveillance du Conclave paraît moins stable.",
            "requires": ["split_day_5"],
            "teleportable": True,
        },
        {
            "id": "day_6_incident",
            "title": "Jour 6 — Incident système",
            "short": "J6",
            "label": "_6_0_1_REVEIL_CHAMBRE",
            "category": "day",
            "kind": "day",
            "x": 4260,
            "y": 390,
            "summary": "Le vote sur la libre circulation tourne au fiasco. Kami se déforme et laisse filtrer une menace.",
            "choice": "Rejeter un texte devenu dangereux.",
            "consequence": "Le silence de Kami commence.",
            "requires": ["day_5_choice_observation"],
            "required_variables": {"vote1": "NON"},
            "teleportable": True,
        },
        {
            "id": "day_6_price_of_yes",
            "title": "Jour 6 — Le prix du oui",
            "short": "J6",
            "label": "_6_1_0_REVEIL_CHAMBRE",
            "category": "day",
            "kind": "day",
            "x": 4260,
            "y": 640,
            "summary": "Après l'adoption du commerce, la libre circulation déchire Limen. Ryn tente de forcer une issue avant le vote.",
            "choice": "Défendre le droit de Sael à voter malgré le prix politique du refus.",
            "consequence": "Le vote échoue, la violence fracture le groupe et le chapitre 2_1 se referme.",
            "requires": ["day_5_trade"],
            "required_variables": {"vote1": "OUI"},
            "teleportable": True,
        },
        {
            "id": "day_7_1_0",
            "title": "Jour 7 — La passagère",
            "short": "J7",
            "label": "_7_1_0_CANON",
            "category": "day",
            "kind": "day",
            "x": 4640,
            "y": 640,
            "summary": "Le groupe découvre une jeune femme dissimulée dans la livraison et doit décider s'il la cache ou s'il révèle sa présence à Kami.",
            "choice": "Cacher la rescapée ou la déclarer à Kami.",
            "consequence": "La journée se divise entre un transfert clandestin vers la chambre d'Iris et une prise en charge déclarée à l'infirmerie.",
            "requires": ["day_6_price_of_yes"],
            "required_variables": {"vote1": "OUI"},
            "teleportable": True,
        },
        {
            "id": "day_7_1_0_0",
            "title": "Jour 7 — Passagère clandestine",
            "short": "J7",
            "label": "_7_1_0_CACHER_PLAN",
            "category": "day",
            "kind": "day",
            "x": 5020,
            "y": 560,
            "summary": "Kael pirate les serveurs pendant que le groupe transporte clandestinement la jeune femme jusqu'à la chambre d'Iris.",
            "choice": "Cacher la rescapée à Kami.",
            "consequence": "Le groupe gagne une alliée potentielle, mais risque l'exécution si le secret est découvert.",
            "requires": ["day_7_1_0"],
            "required_variables": {"vote1": "OUI"},
            "teleportable": True,
        },
        {
            "id": "day_7_1_0_1",
            "title": "Jour 7 — Sursis déclaré",
            "short": "J7",
            "label": "_7_1_0_DECLARER_PLACEHOLDER",
            "category": "day",
            "kind": "day",
            "x": 5020,
            "y": 720,
            "summary": "Le groupe révèle la présence de la jeune femme à Kami et obtient un sursis pour la soigner à l'infirmerie.",
            "choice": "Déclarer la rescapée et exiger son transfert médical.",
            "consequence": "Kami cède temporairement ; le transport jusqu'à l'infirmerie met la coordination du groupe à l'épreuve.",
            "requires": ["day_7_1_0"],
            "required_variables": {"vote1": "OUI"},
            "teleportable": True,
        },
        {
            "id": "vote_circulation",
            "title": "Vote — Libre circulation",
            "short": "Vote II",
            "label": "_6_0_1_VOTE",
            "category": "vote",
            "kind": "vote",
            "x": 4640,
            "y": 390,
            "summary": "Le Conclave vote dans un climat de dégradation système. Le texte ne paraît plus fiable.",
            "choice": "Maintenir l'ordre ou refuser une application incontrôlée.",
            "consequence": "Le rejet ouvre une séquence de silence et d'anomalies.",
            "requires": ["day_6_incident"],
            "teleportable": True,
        },
        {
            "id": "day_7_silence",
            "title": "Jour 7 — Silence de Kami",
            "short": "J7",
            "label": "_7_0_1_REVEIL_CHAMBRE",
            "category": "day",
            "kind": "day",
            "x": 5020,
            "y": 390,
            "summary": "Kami ne parle plus. Le calme apparent révèle des disparitions de matériel et l'arrêt des exécutions.",
            "choice": "Profiter du calme ou chercher les fissures.",
            "consequence": "Le Conclave découvre que le système a changé sans prévenir.",
            "requires": ["vote_circulation"],
            "teleportable": True,
        },
        {
            "id": "day_8_memories",
            "title": "Jour 8 — Souvenirs volés",
            "short": "J8",
            "label": "_8_0_1_REVEIL_CHAMBRE",
            "category": "day",
            "kind": "day",
            "x": 5400,
            "y": 390,
            "summary": "Des objets personnels disparaissent. Les souvenirs intimes deviennent des preuves et des armes.",
            "choice": "Enquêter dans la chambre et soutenir Kael.",
            "consequence": "La menace devient personnelle.",
            "requires": ["day_7_silence"],
            "teleportable": True,
        },
        {
            "id": "day_8_1_0_0",
            "title": "Jour 8 — Le réveil d'Anya",
            "short": "J8",
            "label": "_8_1_0_0_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 5400,
            "y": 560,
            "summary": "Anya se réveille dans la chambre d'Iris et découvre qu'elle a été recueillie au cœur du Conclave.",
            "choice": "Gagner sa confiance tout en continuant à cacher sa présence à Kami.",
            "consequence": "Une visite inattendue de Ryn fait planer le doute sur la sécurité du secret.",
            "requires": ["day_7_1_0_0"],
            "required_variables": {"vote1": "OUI"},
            "teleportable": True,
        },
        {
            "id": "day_9_1_0_0",
            "title": "Jour 9 — Ce que Ryn savait",
            "short": "J9",
            "label": "_9_1_0_0_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 5780,
            "y": 560,
            "summary": "Noam cherche à comprendre pourquoi Ryn connaissait la présence d'Anya et découvre son intérêt pour les réseaux de passeurs.",
            "choice": "Préserver le secret d'Anya sans confronter directement Ryn.",
            "consequence": "Le silence de Ryn protège temporairement Anya, mais ses questions sur les contrôles de marchandises restent inquiétantes.",
            "requires": ["day_8_1_0_0"],
            "required_variables": {"vote1": "OUI"},
            "teleportable": True,
        },
        {
            "id": "day_10_1_0_0",
            "title": "Jour 10 — Les passages de Ryn",
            "short": "J10",
            "label": "_10_1_0_0_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 6160,
            "y": 720,
            "summary": "Noam remonte la piste des questions de Ryn et découvre comment les archives peuvent servir à organiser des passages clandestins.",
            "choice": "Aider Ryn à exploiter les failles du système ou refuser de participer à son plan.",
            "consequence": "Le secret d'Anya est préservé, mais Noam doit choisir jusqu'où il accepte de contourner les contrôles de Kami.",
            "requires": ["day_9_1_0_0"],
            "required_variables": {"vote1": "OUI"},
            "teleportable": True,
        },
        {
            "id": "day_9_kami_return",
            "title": "Jour 9 — Retour de Kami",
            "short": "J9",
            "label": "_9_0_1_REVEIL_CHAMBRE",
            "category": "day",
            "kind": "day",
            "x": 5780,
            "y": 390,
            "summary": "Kami revient dans un Conclave déjà fracturé. Le système vivant est désormais impossible à ignorer.",
            "choice": "Comprendre ce que Kami surveille encore.",
            "consequence": "La chronologie entre dans une phase plus dangereuse.",
            "requires": ["day_8_memories"],
            "teleportable": True,
        },
        {
            "id": "day_10_0_1_0",
            "title": "Jour 10 — Conséquence directe",
            "short": "J10",
            "label": "_10_0_1_0_REVEIL_CHAMBRE",
            "category": "day",
            "kind": "day",
            "x": 6160,
            "y": 250,
            "summary": "Branche alternative du Jour 10 après l'échec du vote limenois. Le Conclave commence la journée sous le poids immédiat du Commandement IV.",
            "choice": "Assumer les conséquences du vote refusé.",
            "consequence": "La route sombre du Jour 10 reste à développer.",
            "requires": ["day_9_kami_return"],
            "teleportable": True,
        },
        {
            "id": "day_10_0_1_1",
            "title": "Jour 10 — Matinée lourde",
            "short": "J10",
            "label": "_10_0_1_1_REVEIL_CHAMBRE",
            "category": "day",
            "kind": "day",
            "x": 6160,
            "y": 530,
            "summary": "Noam se réveille avec un mal de crâne inhabituel dans un Conclave trop chaud et trop silencieux. À la cafétéria, Elias annonce que la majorité des campements s'est dispersée, mais Ryn accuse Kami d'avoir piégé tout le monde.",
            "choice": "Rejoindre la cafétéria et empêcher la discussion de rompre autour de la table.",
            "consequence": "La colère contre Kami devient un risque interne pour le groupe.",
            "requires": ["day_9_kami_return"],
            "teleportable": True,
        },
        {
            "id": "day_11_0_1_1",
            "title": "Jour 11 — Archives effacées",
            "short": "J11",
            "label": "_11_0_1_1_REVEIL_CHAMBRE",
            "category": "day",
            "kind": "day",
            "x": 6540,
            "y": 530,
            "summary": "Encore affaibli par sa fièvre, Noam recherche la silhouette aperçue la veille et découvre que les images de surveillance ont été effacées.",
            "choice": "Rejoindre la cafétéria et empêcher la discussion de rompre autour de la table.",
            "consequence": "La colère contre Kami devient un risque interne pour le groupe.",
            "requires": ["day_10_0_1_1"],
            "teleportable": True,
        },
        {
            "id": "day_12_0_1_1",
            "title": "Jour 12 — Intrusion",
            "short": "J12",
            "label": "_12_0_1_1_REVEIL_CHAMBRE",
            "category": "day",
            "kind": "day",
            "x": 6920,
            "y": 530,
            "summary": "Noam se réveille en sursaut après un bruit dans sa chambre. La fouille transforme le doute en menace intime.",
            "choice": "Fouiller la chambre malgré la peur de céder à la paranoïa.",
            "consequence": "Le soupçon d'une intrusion récente s'ajoute à la méfiance envers le groupe.",
            "requires": ["day_11_0_1_1"],
            "teleportable": True,
        },
        {
            "id": "day_13_0_1_1_0",
            "title": "Jour 13 — Intrusion",
            "short": "J13",
            "label": "_13_0_1_1_0_REVEIL_CHAMBRE",
            "category": "day",
            "kind": "day",
            "x": 7300,
            "y": 530,
            "summary": "Noam se réveille en sursaut alors que son brouilleur se fait démonter.",
            "choice": "Fouiller la chambre malgré la peur de céder à la paranoïa.",
            "consequence": "Le soupçon d'une intrusion récente s'ajoute à la méfiance envers le groupe.",
            "requires": ["day_12_0_1_1"],
            "teleportable": True,
        },
        {
            "id": "day_14_0_1_1_0",
            "title": "Jour 14 — Intrusion",
            "short": "J14",
            "label": "_14_0_1_1_0_REVEIL_CHAMBRE",
            "category": "day",
            "kind": "day",
            "x": 7680,
            "y": 530,
            "summary": "Noam se réveille en sursaut alors que son brouilleur se fait démonter.",
            "choice": "Fouiller la chambre malgré la peur de céder à la paranoïa.",
            "consequence": "Le soupçon d'une intrusion récente s'ajoute à la méfiance envers le groupe.",
            "requires": ["day_13_0_1_1_0"],
            "teleportable": True,
        },
        {
            "id": "day_15_0_1_1_0",
            "title": "Jour 15 — Images impossibles",
            "short": "J15",
            "label": "_15_0_1_1_0_REVEIL_CHAMBRE",
            "category": "day",
            "kind": "day",
            "x": 8060,
            "y": 530,
            "summary": "Noam doit choisir entre le vote sur ARCHIVE et son rendez-vous avec Kael.",
            "choice": "Participer au vote ou rejoindre Kael.",
            "consequence": "Deux chronologies peuvent s'ouvrir à partir de cette décision.",
            "requires": ["day_14_0_1_1_0"],
            "required_variables": {"day_id": 15, "current_day": 15, "current_period": "Matin"},
            "teleportable": True,
        },
        {
            "id": "critical_choice_j15_vote",
            "title": "CRITICAL CHOICE — Le vote ou Kael",
            "short": "CHOIX",
            "label": "_15_0_1_1_0_CHOIX_VOTE",
            "category": "scene",
            "kind": "divergence",
            "x": 8250,
            "y": 530,
            "summary": "Noam hésite entre rejoindre les représentants au vote et retrouver Kael dans l'Observation.",
            "choice": "Participer au vote ou rejoindre Kael.",
            "consequence": "Le vote sur ARCHIVE et le rendez-vous avec Kael ouvrent deux branches distinctes.",
            "requires": ["day_15_0_1_1_0"],
            "required_variables": {"day_id": 15, "current_day": 15, "current_period": "Après-midi"},
            "teleportable": True,
        },
        {
            "id": "j15_kael_route",
            "title": "Jour 15 — Rejoindre Kael",
            "short": "BRANCHE",
            "label": "_15_0_1_1_0_ROUTE_KAEL",
            "category": "scene",
            "kind": "route",
            "x": 8340,
            "y": 530,
            "summary": "Noam accompagne Kael à l'Observation.",
            "choice": "Rejoindre Kael.",
            "consequence": "Les archives s'ouvrent en leur absence.",
            "requires": ["critical_choice_j15_vote"],
            "required_variables": {"day_id": 15, "current_day": 15, "current_period": "Après-midi"},
            "teleportable": True,
        },
        {
            "id": "j15_archive_debate",
            "title": "Débat — Ouverture des archives",
            "short": "DÉBAT",
            "label": "_15_0_1_1_0_PARTICIPER_VOTE",
            "category": "scene",
            "kind": "vote",
            "x": 8340,
            "y": 720,
            "summary": "Noam participe au cinquième débat sans Kael.",
            "choice": "Réfuter l'argument de Julian sur les données personnelles.",
            "consequence": "La position d'une représentante bascule.",
            "requires": ["critical_choice_j15_vote"],
            "required_variables": {"day_id": 15, "current_day": 15, "current_period": "Après-midi"},
            "teleportable": True,
        },
        {
            "id": "j15_archive_rejected",
            "title": "Vote — Archives fermées",
            "short": "REJET",
            "label": "j15_vote_archive_evening",
            "category": "scene",
            "kind": "vote",
            "x": 8420,
            "y": 720,
            "summary": "L'amendement est rejeté ; Noam passe la soirée avec Iris.",
            "choice": "Partager ou conserver les provisions.",
            "consequence": "Les archives restent fermées.",
            "requires": ["j15_archive_debate"],
            "teleportable": True,
        },
        {
            "id": "day_16_0_1_1_0",
            "title": "Jour 16 — Mémoire altérée",
            "short": "J16",
            "label": "_16_0_1_1_0_REVEIL_CHAMBRE",
            "category": "day",
            "kind": "day",
            "x": 8440,
            "y": 530,
            "summary": "Noam se réveille avec un trou net dans sa mémoire. Aux archives, Sael et lui découvrent la procédure M16 — altération mnésique — dans leurs dossiers médicaux.",
            "choice": "Chercher une preuve qui ne dépende ni des souvenirs de Noam ni de ceux de Kael.",
            "consequence": "Les deux dates et la mention Accès mnésique permettent de relier les pertes de mémoire à M16.",
            "requires": ["j15_kael_route"],
            "required_variables": {"day_id": 16, "current_day": 16, "current_period": "Matin"},
            "teleportable": True,
        },
        {
            "id": "day_17_0_1_1_0",
            "title": "Jour 17 — Les murs répondent",
            "short": "J17",
            "label": "_17_0_1_1_0_ANNONCE_KAMI",
            "category": "day",
            "kind": "day",
            "x": 8820,
            "y": 530,
            "summary": "Les représentants découvrent que douze dossiers portent la mention M16 et suspendent les votes. Kami leur répond que le Conclave prendra fin au jour 21 s'ils persistent.",
            "choice": "Maintenir la protestation puis ouvrir la grille derrière laquelle Noam entend du mouvement.",
            "consequence": "Le conduit relie les chambres et mène à une treizième ouverture où une présence laisse une trace fraîche.",
            "requires": ["day_16_0_1_1_0"],
            "required_variables": {"day_id": 17, "current_day": 17, "current_period": "Matin"},
            "teleportable": True,
        },
        {
            "id": "day_18_0_1_1_0",
            "title": "Jour 18 — Derrière les murs",
            "short": "J18",
            "label": "_18_0_1_1_0_REVEIL_CHAMBRE",
            "category": "day",
            "kind": "day",
            "x": 9200,
            "y": 530,
            "summary": "Mara rejoint Noam dans le réseau technique. Ils découvrent une salle de maintenance des Goumi, plusieurs embranchements et une trappe qu'ils ne peuvent pas ouvrir.",
            "choice": "Explorer avec Mara tout en gardant un chemin de retour vers les dortoirs.",
            "consequence": "Noam prévient Elias, mais une présence circule encore derrière sa grille pendant la nuit.",
            "requires": ["day_17_0_1_1_0"],
            "required_variables": {"day_id": 18, "current_day": 18, "current_period": "Nuit"},
            "teleportable": True,
        },
        {
            "id": "day_19_0_1_1_0",
            "title": "Jour 19 — Elle était là",
            "short": "J19",
            "label": "_19_0_1_1_0_REVEIL_CHAMBRE",
            "category": "day",
            "kind": "day",
            "x": 9580,
            "y": 530,
            "summary": "Mara affirme n'avoir jamais exploré les conduits avec Noam. Le groupe sécurise les chambres, mais Noam retourne seul dans le réseau en suivant les bruits.",
            "choice": "Poursuivre la présence malgré l'épuisement, armé d'une lampe et d'un couteau.",
            "consequence": "Dans la salle des Goumi, Noam découvre le corps immobile de Mara alors qu'il l'a vue vivante le matin même.",
            "requires": ["day_18_0_1_1_0"],
            "required_variables": {"day_id": 19, "current_day": 19, "current_period": "Matin"},
            "teleportable": True,
        },
        {
            "id": "day_20_0_1_1_0",
            "title": "Jour 20 — Le corps disparu",
            "short": "J20",
            "label": "_20_0_1_1_0_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 9960,
            "y": 530,
            "summary": "Noam annonce la mort de Mara avant de la voir entrer vivante dans la cafétéria. De retour dans la salle cachée avec Iris et Kael, il découvre que le corps a disparu.",
            "choice": "Maintenir son récit malgré le doute des autres et la disparition de toute preuve.",
            "consequence": "Iris assomme Noam après une lutte. Attaché à l'infirmerie, il conclut qu'un traître agit parmi eux.",
            "requires": ["day_19_0_1_1_0"],
            "required_variables": {"day_id": 20, "current_day": 20, "current_period": "Matin"},
            "teleportable": True,
        },
        {
            "id": "split_noam_iris",
            "title": "CRITICAL CHOICE — Le couteau",
            "short": "CHOIX",
            "label": "_20_0_1_1_IRIS_CONFRONTATION",
            "category": "scene",
            "kind": "divergence",
            "x": 10340,
            "y": 530,
            "summary": "Dans la salle des Goumi, Iris demande une dernière fois à Noam de poser le couteau. Le choix de le garder ou de le lâcher sépare définitivement les routes.",
            "choice": "Lâcher le couteau ou le garder.",
            "consequence": "Le garder déclenche la confrontation et les QTE. Le lâcher ouvre une route fondée sur la confiance d'Iris et la question de Kael.",
            "requires": ["day_20_0_1_1_0"],
            "teleportable": True,
        },
        {
            "id": "qte_noam_iris",
            "title": "Confrontation — Noam / Iris",
            "short": "QTE",
            "label": "_20_0_1_1_GARDER_COUTEAU",
            "category": "scene",
            "kind": "divergence",
            "x": 10720,
            "y": 330,
            "summary": "Noam refuse de lâcher le couteau. Iris tente de le désarmer et la confrontation devient physique.",
            "choice": "Réussir ou rater les quatre QTE.",
            "consequence": "La réussite débloque la fin gratuite. Sans le DLC, l’échec permet de recommencer la séquence.",
            "requires": ["split_noam_iris"],
            "required_variables": {"j20_knife_choice": "keep"},
            "teleportable": True,
        },
        {
            "id": "choice_kael_depart",
            "title": "CRITICAL CHOICE — La navette",
            "short": "CHOIX",
            "label": "_20_0_1_1_KAEL_QUESTION",
            "category": "scene",
            "kind": "divergence",
            "x": 10720,
            "y": 730,
            "summary": "Après que Noam a lâché le couteau et quitté la salle avec Iris et Kael, Kael lui pose une question étrange sur le départ du lendemain et quelqu'un qui resterait coincé derrière.",
            "choice": "Partir malgré tout ou rester s'il existe encore une chance de sauver celui qui reste.",
            "consequence": "La réponse de Noam détermine la position de Kael et ouvre deux entrées différentes pour le Jour 21.",
            "requires": ["split_noam_iris"],
            "required_variables": {"j20_knife_choice": "drop"},
            "teleportable": True,
        },
        {
            "id": "day_21_0_1_1_0",
            "title": "Jour 21 — Écho des cendres",
            "short": "J21",
            "label": "_21_0_1_1_0_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 11100,
            "y": 470,
            "summary": "Après l'échec de la confrontation avec Iris, Noam se retrouve attaché à l'infirmerie. Mara neutralise la caméra avant qu'un double parfait de Noam ne sorte du conduit.",
            "choice": "Route issue du couteau gardé et des QTE échoués.",
            "consequence": "Le double tue Noam, prend sa place et quitte le Conclave avec les autres représentants.",
            "requires": ["qte_noam_iris"],
            "required_variables": {"j20_knife_choice": "keep", "day_id": 21, "current_day": 21, "current_period": "Matin"},
            "teleportable": True,
        },
        {
            "id": "day_21_kael_leave",
            "title": "Jour 21 — Partir demain",
            "short": "J21",
            "label": "_21_0_1_1_0_1_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 11100,
            "y": 690,
            "summary": "Noam répond à Kael qu'il monterait dans la navette si rester ne pouvait plus sauver la personne coincée derrière.",
            "choice": "« Je monte dans la navette. »",
            "consequence": "Cette réponse ouvre la branche où la priorité donnée au départ immédiat pèsera sur les décisions des doubles.",
            "requires": ["choice_kael_depart"],
            "required_variables": {"j20_knife_choice": "drop", "j20_kael_depart_choice": "leave", "day_id": 21, "current_day": 21, "current_period": "Matin"},
            "teleportable": True,
        },
        {
            "id": "ending_at_my_place",
            "title": "FIN — À ma place",
            "short": "FIN",
            "label": "_21_0_1_1_0_1_FIN_A_MA_PLACE",
            "category": "ending",
            "kind": "ending",
            "x": 11480,
            "y": 620,
            "summary": "Le double de Noam remporte la lutte, élimine l'original et monte dans la navette sous son identité.",
            "choice": "Échouer au QTE contre le double de Noam.",
            "consequence": "Le double retourne sur Terre à la place de Noam, avec ses souvenirs et son attachement à Juliette.",
            "requires": ["day_21_kael_leave"],
            "teleportable": True,
        },
        {
            "id": "ending_left_behind",
            "title": "FIN — Celui qu'on laisse derrière",
            "short": "FIN",
            "label": "_21_0_1_1_0_1_FIN_LAISSE_DERRIERE",
            "category": "ending",
            "kind": "ending",
            "x": 11480,
            "y": 790,
            "summary": "Noam survit à l'attaque avec l'aide d'Iris et quitte le Conclave, tandis que son double reste attaché dans la station.",
            "choice": "Réussir le QTE contre le double de Noam.",
            "consequence": "Noam applique sa propre réponse de la veille : il monte dans la navette et laisse son double derrière lui.",
            "requires": ["day_21_kael_leave"],
            "teleportable": True,
        },
        {
            "id": "day_21_kael_stay",
            "title": "Jour 21 — Ne laisser personne",
            "short": "J21",
            "label": "_21_0_1_1_0_0_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 11100,
            "y": 870,
            "summary": "Le départ est annulé : certains représentants ont demandé à poursuivre le Conclave jusqu'au jour 30. Une anomalie apparaît ensuite dans la livraison.",
            "choice": "« Je reste s'il y a encore une chance de le sortir. »",
            "consequence": "Les doubles prolongent le Conclave. Des plaques métalliques destinées à être automatiquement réapprovisionnées sont introuvables.",
            "requires": ["choice_kael_depart"],
            "required_variables": {"j20_knife_choice": "drop", "j20_kael_depart_choice": "stay", "day_id": 21, "current_day": 21, "current_period": "Matin"},
            "teleportable": True,
        },
        {
            "id": "day_22_0_1_1_0_0",
            "title": "Jour 22 — Derrière les murs",
            "short": "J22",
            "label": "_22_0_1_1_0_0_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 11480,
            "y": 930,
            "summary": "Une plaisanterie sur les fantômes pousse Iris à rappeler que du matériel disparu avait déjà été retrouvé dans la salle cachée. Elias part seul vérifier les conduits et revient changé.",
            "choice": "Suite de la route « Je reste s'il y a encore une chance de le sortir. »",
            "consequence": "Elias est remplacé par son double, les plaques de fortune sont abandonnées et Kami annonce pour le jour 24 un nouveau Commandement sur le toit, l'eau et la nourriture.",
            "requires": ["day_21_kael_stay"],
            "required_variables": {"j20_knife_choice": "drop", "j20_kael_depart_choice": "stay", "day_id": 22, "current_day": 22, "current_period": "Matin", "j22_elias_replaced": False, "j22_vote_announced": False},
            "teleportable": True,
        },
        {
            "id": "day_23_0_1_1_0_0",
            "title": "Jour 23 — Rien dans sa tête",
            "short": "J23",
            "label": "_23_0_1_1_0_0_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 11860,
            "y": 930,
            "summary": "Sael s'inquiète des hallucinations de Noam et lui fait passer une batterie d'examens à l'infirmerie sous la surveillance d'Iris. L'IRM ne révèle aucune anomalie.",
            "choice": "Accepter de vérifier si les visions de Noam ont une origine médicale.",
            "consequence": "L'hypothèse d'un trouble neurologique perd du poids : si Noam a bien vu Mara morte, le problème est ailleurs.",
            "requires": ["day_22_0_1_1_0_0"],
            "required_variables": {"j20_knife_choice": "drop", "j20_kael_depart_choice": "stay", "day_id": 23, "current_day": 23, "current_period": "Matin"},
            "teleportable": True,
        },
        {
            "id": "day_24_0_1_1_0_0",
            "title": "Jour 24 — Les besoins vitaux",
            "short": "J24",
            "label": "_24_0_1_1_0_0_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 12240,
            "y": 930,
            "summary": "Le groupe débat du Commandement sur le toit, l'eau et l'alimentation. Aux archives, Noam peut encourager Tomas à examiner les coûts de production et ouvrir une route où le vote échoue.",
            "choice": "Convaincre Tomas d'accepter un progrès imparfait, ou enquêter sur les moyens de production avant le vote.",
            "consequence": "Sans enquête, le Commandement est adopté. Avec enquête, Tomas découvre Keyper-IIB et des unités ÉID-0, puis vote contre.",
            "requires": ["day_23_0_1_1_0_0"],
            "required_variables": {"j20_knife_choice": "drop", "j20_kael_depart_choice": "stay", "day_id": 24, "current_day": 24, "current_period": "Matin", "j24_vital_vote": None, "j24_production_inquiry": False},
            "teleportable": True,
        },
        {
            "id": "critical_choice_j24_production",
            "title": "CRITICAL CHOICE — Le prix du progrès",
            "short": "CHOIX",
            "label": "_24_0_1_1_0_0_ARCHIVES_ARRIVEE",
            "category": "route",
            "kind": "divergence",
            "x": 12350,
            "y": 1320,
            "summary": "Aux archives, Noam peut inciter Tomas à vérifier les conséquences de la production mondiale plutôt que de défendre immédiatement le texte.",
            "choice": "Accepter un progrès imparfait ou chercher comment Kami financera les besoins vitaux.",
            "consequence": "L'enquête révèle les quotas de Keyper-IIB et conduit Tomas à voter contre au Conclave.",
            "requires": ["day_24_0_1_1_0_0"],
            "required_variables": {"day_id": 24, "current_day": 24, "current_period": "Matin", "j24_production_inquiry": False},
            "teleportable": True,
        },
        {
            "id": "vote_vital_needs_j24",
            "title": "Vote — Besoins vitaux",
            "short": "Vote J24",
            "label": "_24_0_1_1_0_0_VOTE",
            "category": "vote",
            "kind": "vote",
            "x": 12430,
            "y": 760,
            "summary": "Le Conclave vote sur un nouveau Commandement garantissant un toit, de l'eau potable et une alimentation suffisante.",
            "choice": "Noam vote pour ou s'abstient ; Tomas vote pour si Noam lui a conseillé un progrès imparfait.",
            "consequence": "Sur la route sans recherches, aucun vote contre et le Commandement est adopté.",
            "requires": ["day_24_0_1_1_0_0"],
            "required_variables": {"j24_vital_vote": None, "j24_production_inquiry": False},
            "teleportable": True,
        },
        {
            "id": "vote_vital_needs_j24_rejet",
            "title": "Vote J24 — Un seul contre",
            "short": "Vote J24",
            "label": "_24_0_1_1_0_0_CONCLAVE_PRODUCTION_DEBAT",
            "category": "vote",
            "kind": "vote",
            "x": 12520,
            "y": 1580,
            "summary": "Tomas présente le relevé Keyper-IIB, refuse de voter sans comprendre les quotas et annonce qu'il votera contre.",
            "choice": "Maintenir le rejet de Tomas, malgré les protestations de Julian et d'Elen.",
            "consequence": "Un vote contre suffit : le nouveau Commandement est rejeté.",
            "requires": ["critical_choice_j24_production"],
            "required_variables": {"j24_production_inquiry": True, "day_id": 24, "current_day": 24, "current_period": "Après-midi", "j24_vital_vote": None},
            "teleportable": True,
        },
        {
            "id": "day_25_0_1_1_0_1",
            "title": "Jour 25 — Le Bouc émissaire",
            "short": "J25",
            "label": "_25_0_1_1_0_1_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 12620,
            "y": 1890,
            "summary": "Après le veto de Tomas, Kami diffuse des manifestations de masse. Noam et Nyra défendent Tomas, qui cherche Keyper-IIB dans la salle d'observation et examine un appareil étrange. Le soir, Kami annonce des morts et le vote J27. Noam voit Elen parler à Tomas et croise Nyra près des chambres.",
            "choice": "Soutenir Tomas face au groupe et choisir avec qui parler au temps de pause.",
            "consequence": "Les manifestations tournent à la violence. Tomas s'isole ; des éléments discrets de son enquête et des déplacements du soir préparent le mystère du jour 26.",
            "requires": ["vote_vital_needs_j24_rejet"],
            "required_variables": {"j24_production_inquiry": True, "day_id": 25, "current_day": 25, "current_period": "Matin", "j25_01_appareil_remarque": False, "j25_01_nyra_croisee": False},
            "teleportable": True,
        },
        {
            "id": "day_26_0_1_1_0_1",
            "title": "Jour 26 — La chambre close",
            "short": "J26",
            "label": "_26_0_1_1_0_1_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 13000,
            "y": 1890,
            "summary": "Découverte du corps de Tomas, enquête interactive et procès collectif en sept phases.",
            "choice": "Examiner les preuves, confronter les témoignages et reconstituer les faits.",
            "consequence": "Le groupe rend son verdict et suspend le vote du lendemain.",
            "requires": ["day_25_0_1_1_0_1"],
            "required_variables": {"j24_production_inquiry":True,"day_id":26,"current_day":26,"current_period":"Matin","j26_alt_boycott":False,"kd_tomas_verdict":"sael","kd_tomas_secret":False,"kd_tomas_release":False,"kd_tomas_trial_done":False,"kd_tomas_ending":""},
            "teleportable": True,
        },
        {
            "id": "day_27_0_1_1_0_1",
            "title": "Jour 27 — Le verdict",
            "short": "J27",
            "label": "_27_0_1_1_0_1_B_ENTRY",
            "category": "day",
            "kind": "day",
            "x": 13950,
            "y": 1890,
            "summary": "Le groupe doit vivre avec la décision prise la veille.",
            "choice": "Poursuivre les événements de la route.",
            "consequence": "Le départ approche.",
            "requires": ["day_26_0_1_1_0_1"],
            "required_variables": {"j24_production_inquiry":True,"day_id":27,"current_day":27,"current_period":"Matin","kd_tomas_verdict":"sael","kd_tomas_trial_done":True,"j29a_nyra_detained":False,"kd_tomas_release":False},
            "teleportable": True,
        },
        {
            "id": "day_28_0_1_1_0_1",
            "title": "Jour 28 — Une absence",
            "short": "J28",
            "label": "_28_0_1_1_0_1_B_ENTRY",
            "category": "day",
            "kind": "day",
            "x": 14330,
            "y": 1890,
            "summary": "Une représentante manque à l’appel.",
            "choice": "La rechercher dans les salles et les couloirs.",
            "consequence": "Une découverte remet en question les événements précédents.",
            "requires": ["day_27_0_1_1_0_1"],
            "required_variables": {"j24_production_inquiry":True,"day_id":28,"current_day":28,"current_period":"Matin","kd_tomas_verdict":"sael","kd_tomas_trial_done":True,"j29a_nyra_detained":False,"kd_tomas_release":False},
            "teleportable": True,
        },
        {
            "id": "day_29_0_1_1_0_1",
            "title": "Jour 29 — Ce qu'on croyait savoir",
            "short": "J29",
            "label": "_29_0_1_1_0_1_B_ENTRY",
            "category": "day",
            "kind": "day",
            "x": 14710,
            "y": 1890,
            "summary": "Le verdict du procès est réexaminé à la lumière des nouvelles découvertes.",
            "choice": "Relire les documents et retrouver les autres représentants.",
            "consequence": "Les préparatifs du départ reprennent.",
            "requires": ["day_28_0_1_1_0_1"],
            "required_variables": {"j24_production_inquiry":True,"day_id":29,"current_day":29,"current_period":"Matin","kd_tomas_verdict":"sael","kd_tomas_trial_done":True,"j29a_nyra_detained":False,"kd_tomas_release":False},
            "teleportable": True,
        },
        {
            "id": "day_30_0_1_1_0_1",
            "title": "Jour 30 — Le retour",
            "short": "J30",
            "label": "_30_0_1_1_0_1_B_ENTRY",
            "category": "day",
            "kind": "day",
            "x": 15090,
            "y": 1890,
            "summary": "Les représentants se préparent à quitter le Conclave.",
            "choice": "Transmettre les documents et retrouver les autres.",
            "consequence": "Retour sur Terre.",
            "requires": ["day_29_0_1_1_0_1"],
            "required_variables": {"j24_production_inquiry":True,"day_id":30,"current_day":30,"current_period":"Matin","kd_tomas_verdict":"sael","kd_tomas_trial_done":True,"j29a_nyra_detained":False,"kd_tomas_release":False},
            "teleportable": True,
        },
        {
            "id": "tomas_hidden_verdict",
            "title": "Verdict — Contre-enquête",
            "short": "Verdict",
            "label": "_26_0_1_1_0_1_VERDICT_NYRA_DISCOVERED",
            "category": "route",
            "kind": "divergence",
            "x": 13400,
            "y": 2130,
            "summary": "",
            "choice": "",
            "consequence": "",
            "requires": [
                "day_26_0_1_1_0_1"
            ],
            "required_variables": {},
            "teleportable": False,
            "hidden_until_discovered": False
        },
        {
            "id": "day_tomas_nyra_27",
            "title": "Jour 27 — La prisonnière",
            "short": "J27",
            "label": "_27_0_1_1_0_1_A_ENTRY",
            "category": "day",
            "kind": "day",
            "x": 13950,
            "y": 2130,
            "summary": "La décision du groupe entraîne une détention sous surveillance.",
            "choice": "Parler aux représentants après le procès.",
            "consequence": "Le groupe prépare le retour.",
            "requires": [
                "tomas_hidden_verdict"
            ],
            "required_variables": {
                "j24_production_inquiry": True,
                "day_id": 27,
                "current_day": 27,
                "current_period": "Matin",
                "kd_tomas_verdict": "nyra",
                "kd_tomas_trial_done": True,
                "kd_tomas_secret": True,
                "j29a_nyra_detained": True
            },
            "teleportable": True,
            "hidden_until_discovered": False
        },
        {
            "id": "day_tomas_nyra_28",
            "title": "Jour 28 — Interférences",
            "short": "J28",
            "label": "_28_0_1_1_0_1_A_ENTRY",
            "category": "day",
            "kind": "day",
            "x": 14330,
            "y": 2130,
            "summary": "Des dysfonctionnements inquiétants affectent les communications.",
            "choice": "Comprendre les anomalies avec Kael.",
            "consequence": "L’accès à l’observation est restreint.",
            "requires": [
                "day_tomas_nyra_27"
            ],
            "required_variables": {
                "j24_production_inquiry": True,
                "day_id": 28,
                "current_day": 28,
                "current_period": "Matin",
                "kd_tomas_verdict": "nyra",
                "kd_tomas_trial_done": True,
                "kd_tomas_secret": True,
                "j29a_nyra_detained": True
            },
            "teleportable": True,
            "hidden_until_discovered": False
        },
        {
            "id": "day_tomas_nyra_29",
            "title": "Jour 29 — L'assaut",
            "short": "J29",
            "label": "_29_0_1_1_0_1_A_ENTRY",
            "category": "day",
            "kind": "day",
            "x": 14710,
            "y": 2130,
            "summary": "Une crise majeure interrompt la préparation du départ.",
            "choice": "Retrouver les groupes de représentants et prendre une décision.",
            "consequence": "Le départ ne se déroulera pas comme prévu.",
            "requires": [
                "day_tomas_nyra_28"
            ],
            "required_variables": {
                "j24_production_inquiry": True,
                "day_id": 29,
                "current_day": 29,
                "current_period": "Matin",
                "kd_tomas_verdict": "nyra",
                "kd_tomas_trial_done": True,
                "kd_tomas_secret": True,
                "j29a_nyra_detained": True,
                "kd_tomas_release": False
            },
            "teleportable": True,
            "hidden_until_discovered": False
        },
        {
            "id": "critical_choice_tomas_release",
            "title": "Choix critique — Libérer Nyra",
            "short": "Choix",
            "label": "_29_0_1_1_0_1_TOMAS_RELEASE_CHOICE",
            "category": "route",
            "kind": "divergence",
            "x": 14900,
            "y": 2130,
            "summary": "",
            "choice": "",
            "consequence": "",
            "requires": [
                "day_tomas_nyra_29"
            ],
            "required_variables": {
                "j24_production_inquiry": True,
                "day_id": 29,
                "current_day": 29,
                "current_period": "Matin",
                "kd_tomas_verdict": "nyra",
                "kd_tomas_trial_done": True,
                "kd_tomas_secret": True,
                "j29a_nyra_detained": True
            },
            "teleportable": False,
            "hidden_until_discovered": False
        },
        {
            "id": "day_tomas_nyra_30",
            "title": "Jour 30 — Après l'assaut",
            "short": "J30",
            "label": "_30_0_1_1_0_1_A_ENTRY",
            "category": "day",
            "kind": "day",
            "x": 15090,
            "y": 2130,
            "summary": "",
            "choice": "",
            "consequence": "",
            "requires": [
                "critical_choice_tomas_release"
            ],
            "required_variables": {
                "j24_production_inquiry": True,
                "day_id": 30,
                "current_day": 30,
                "current_period": "Matin",
                "kd_tomas_verdict": "nyra",
                "kd_tomas_trial_done": True,
                "kd_tomas_secret": True,
                "j29a_nyra_detained": True
            },
            "teleportable": False,
            "hidden_until_discovered": False
        },
        {
            "id": "ending_tomas_princesse",
            "title": "Fin — Princesse",
            "short": "FIN",
            "label": "_30_0_1_1_0_1_PRINCESSE_NEW",
            "category": "ending",
            "kind": "ending",
            "x": 15460,
            "y": 2110,
            "summary": "",
            "choice": "",
            "consequence": "",
            "requires": [
                "day_tomas_nyra_30"
            ],
            "required_variables": {
                "j24_production_inquiry": True,
                "day_id": 30,
                "current_day": 30,
                "current_period": "Matin",
                "kd_tomas_verdict": "nyra",
                "kd_tomas_trial_done": True,
                "kd_tomas_secret": True,
                "j29a_nyra_detained": True,
                "kd_tomas_release": True
            },
            "teleportable": True,
            "hidden_until_discovered": False
        },
        {
            "id": "ending_tomas_keyper",
            "title": "Fin — Keyper",
            "short": "FIN",
            "label": "_30_0_1_1_0_1_KEYPER_NEW",
            "category": "ending",
            "kind": "ending",
            "x": 15460,
            "y": 2330,
            "summary": "",
            "choice": "",
            "consequence": "",
            "requires": [
                "day_tomas_nyra_30"
            ],
            "required_variables": {
                "j24_production_inquiry": True,
                "day_id": 30,
                "current_day": 30,
                "current_period": "Matin",
                "kd_tomas_verdict": "nyra",
                "kd_tomas_trial_done": True,
                "kd_tomas_secret": True,
                "j29a_nyra_detained": True,
                "kd_tomas_release": False
            },
            "teleportable": True,
            "hidden_until_discovered": False
        },
        {
            "id": "ending_tomas_bouc",
            "title": "Fin — Le Bouc émissaire",
            "short": "FIN",
            "label": "_30_0_1_1_0_1_BOUC_NEW",
            "category": "ending",
            "kind": "ending",
            "x": 15460,
            "y": 1890,
            "summary": "",
            "choice": "",
            "consequence": "",
            "requires": [
                "day_30_0_1_1_0_1"
            ],
            "required_variables": {
                "j24_production_inquiry": True,
                "day_id": 30,
                "current_day": 30,
                "current_period": "Matin",
                "kd_tomas_verdict": "sael",
                "kd_tomas_release": False
            },
            "teleportable": True,
            "hidden_until_discovered": False
        },
        {
            "id": "day_25_0_1_1_0_0",
            "title": "Jour 25 — La preuve",
            "short": "J25",
            "label": "_25_0_1_1_0_0_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 12620,
            "y": 930,
            "summary": "Iris et Noam retournent dans les conduits après avoir retrouvé un morceau de la veste de Mara. Iris découvre à son tour le corps de Mara alors que sa copie circule toujours dans le Conclave. Le joueur examine la veste intacte, cadre une photographie, puis reproduit le signal frappé à la porte d'Iris.",
            "choice": "Garder temporairement la découverte secrète pour éviter d'alerter les imposteurs.",
            "consequence": "L'existence d'au moins un remplacement devient incontestable. Kami annonce parallèlement le vote du jour 27.",
            "requires": ["vote_vital_needs_j24"],
            "required_variables": {"day_id": 25, "current_day": 25, "current_period": "Matin", "j25_double_proof": False},
            "teleportable": True,
        },
        {
            "id": "day_26_0_1_1_0_0",
            "title": "Jour 26 — La photographie",
            "short": "J26",
            "label": "_26_0_1_1_0_0_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 13000,
            "y": 930,
            "summary": "Noam et Iris ont une preuve de l'existence de deux Mara. Ils doivent décider de la révéler à Kami ou de poursuivre leur enquête en secret.",
            "choice": "Révéler la photographie de Mara ou garder la découverte secrète.",
            "consequence": "Les deux décisions ouvrent des chemins narratifs distincts.",
            "requires": ["day_25_0_1_1_0_0"],
            "required_variables": {"day_id": 26, "current_day": 26, "current_period": "Matin", "j26_camera_tone": None, "j26_public_reveal": False},
            "teleportable": True,
        },
        {
            "id": "critical_choice_j26",
            "title": "CRITICAL CHOICE — La photographie",
            "short": "CHOIX",
            "label": "_26_0_1_1_0_0_DECISION",
            "category": "route",
            "kind": "divergence",
            "x": 13190,
            "y": 930,
            "summary": "Noam et Iris décident s'ils révèlent la photographie de Mara à Kami ou s'ils gardent la découverte secrète.",
            "choice": "Montrer le corps de Mara à Kami ou garder le secret.",
            "consequence": "Le choix sépare la révélation publique de l'infiltration des doubles.",
            "requires": ["day_26_0_1_1_0_0"],
            "required_variables": {"day_id": 26, "current_day": 26, "current_period": "Après-midi", "j26_camera_choice": None},
            "teleportable": True,
        },
        {
            "id": "choice_secret_j26",
            "title": "Jour 26 — Le marché des deux Noam",
            "short": "Secret",
            "label": "_26_0_1_1_0_0_SECRET",
            "category": "route",
            "kind": "divergence",
            "x": 13570,
            "y": 1110,
            "summary": "Noam choisit de garder la photographie secrète. Dans sa chambre, il rencontre son double, accepte un échange temporaire, puis infiltre le laboratoire de Mara, Tomas et Elias.",
            "choice": "Prendre la place de Noam-DG pour découvrir les véritables intentions des doubles.",
            "consequence": "Tomas révèle l'existence de Keyper-IIB et propose une exploration des archives au lendemain.",
            "requires": ["critical_choice_j26"],
            "required_variables": {"day_id": 26, "current_day": 26, "current_period": "Après-midi", "j26_camera_choice": "secret", "j26_photo_revealed": False},
            "teleportable": True,
        },
        {
            "id": "day_27_secret_0_1_1_0_0_1",
            "title": "Jour 27 — Ceux qui n'existent pas",
            "short": "J27",
            "label": "_27_0_1_1_0_0_1_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 14140,
            "y": 1110,
            "summary": "Noam se réveille dans les conduits à l'annonce du vote de 14 h. Elias retient Noam-DG à la maintenance tandis que Tomas fouille les archives et découvre des transferts de doubles vers Keyper-IIB.",
            "choice": "Explorer les documents du laboratoire pendant le vote, puis écouter les révélations et le débat des doubles.",
            "consequence": "Les registres traitent les doubles comme des unités biologiques ; Noam apprend que son double s'est rapproché d'Iris lors du vote.",
            "requires": ["choice_secret_j26"],
            "required_variables": {"day_id": 27, "current_day": 27, "current_period": "Matin", "j26_camera_choice": "secret"},
            "teleportable": True,
        },
        {
            "id": "day_28_secret_0_1_1_0_0_1",
            "title": "Jour 28 — Une place pour deux",
            "short": "J28",
            "label": "_28_0_1_1_0_0_1_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 14520,
            "y": 1110,
            "summary": "Toujours infiltré parmi les doubles, Noam assiste à une réunion de Kael sur les deux districts encore à infiltrer : Harmonie et Nexus. Elias récupère des matériaux pour une dernière copie.",
            "choice": "Choisir entre Iris et Julian comme prochain double, tandis qu'Iris se rapproche du faux Noam par messages.",
            "consequence": "Le choix de cible est conservé pour le jour 29, sans création ni remplacement immédiat.",
            "requires": ["day_27_secret_0_1_1_0_0_1"],
            "required_variables": {"day_id": 28, "current_day": 28, "current_period": "Matin", "j26_camera_choice": "secret", "j26_photo_revealed": False, "j26_secret_infiltration": True},
            "teleportable": True,
        },
        {
            "id": "critical_choice_j28_secret",
            "title": "CRITICAL CHOICE — Iris ou Julian",
            "short": "CHOIX",
            "label": "_28_0_1_1_0_0_1_CHOIX",
            "category": "route",
            "kind": "divergence",
            "x": 14710,
            "y": 1300,
            "summary": "Kael demande à Noam de départager deux stratégies : remplacer Julian, plus accessible, ou Iris, plus risquée mais susceptible de faciliter aussi l'infiltration d'Harmonie.",
            "choice": "Choisir Julian ou Iris comme cible de la dernière copie.",
            "consequence": "Deux branches jouables : Julian mène au J29 « Le prix d’une place » ; Iris mène au J29 « Le passé d’Iris ». La cible est mémorisée dans j28_secret_target.",
            "requires": ["day_28_secret_0_1_1_0_0_1"],
            "required_variables": {"day_id": 28, "current_day": 28, "current_period": "Matin", "j26_camera_choice": "secret", "j26_secret_infiltration": True, "j28_secret_target": None},
            "teleportable": True,
        },
        {
            "id": "choice_j28_secret_julian",
            "title": "Jour 28 — Sacrifier Julian",
            "short": "Julian",
            "label": "_28_0_1_1_0_0_1_JULIAN",
            "category": "route",
            "kind": "divergence",
            "x": 14900,
            "y": 1110,
            "summary": "Noam choisit Julian comme cible de la dernière duplication pour écarter Iris. Elias récupère les composants nécessaires, tandis que les doubles préparent le remplacement.",
            "choice": "Désigner Julian comme représentant de Nexus à remplacer.",
            "consequence": "Dans la nuit du 28 au 29, Noam accompagne Mara et Sael pour éliminer l'original ; Elias, Kael et Nyra préparent le double.",
            "requires": ["critical_choice_j28_secret"],
            "required_variables": {"day_id": 28, "current_day": 28, "current_period": "Matin", "j26_camera_choice": "secret", "j26_secret_infiltration": True, "j28_secret_target": "julian"},
            "teleportable": True,
        },
        {
            "id": "choice_j28_secret_iris",
            "title": "Jour 28 — Sacrifier Iris",
            "short": "Iris",
            "label": "_28_0_1_1_0_0_1_IRIS",
            "category": "route",
            "kind": "divergence",
            "x": 14900,
            "y": 1300,
            "summary": "Noam accepte qu'Iris devienne la cible de la dernière copie pour tenter de faciliter l'infiltration de Nexus et d'Harmonie.",
            "choice": "Désigner Iris comme représentante de Nexus à remplacer.",
            "consequence": "Au J29, Iris est tuée ; le double de Noam est neutralisé. Une copie d’Iris se réveille avec des souvenirs antérieurs à Kami et révèle avoir travaillé sur la machine de duplication pour Reus.",
            "requires": ["critical_choice_j28_secret"],
            "required_variables": {"day_id": 28, "current_day": 28, "current_period": "Matin", "j26_camera_choice": "secret", "j26_secret_infiltration": True, "j28_secret_target": "iris"},
            "teleportable": True,
        },
        {
            "id": "day_29_secret_iris",
            "title": "Jour 29 — Le passé d'Iris",
            "short": "J29",
            "label": "_29_0_1_1_0_0_1_2_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 15100,
            "y": 1300,
            "summary": "Noam, exclu de l'opération par Nyra, assiste impuissant au plan. Le point de vue passe à Noam-DG qui vit une scène romantique avec Iris puis est éloigné par Elias avant le meurtre.",
            "choice": "Vivre les derniers instants d'Iris et assister à la création de son double.",
            "consequence": "Après la mort d'Iris et la neutralisation de Noam-DG, la nouvelle Iris se réveille avant tout transfert de souvenir : elle demande Reus, ne connaît pas Kami et affirme avoir participé à la création de la machine.",
            "requires": ["choice_j28_secret_iris"],
            "required_variables": {"day_id": 29, "current_day": 29, "current_period": "Matin", "j26_camera_choice": "secret", "j26_secret_infiltration": True, "j28_secret_target": "iris", "j29_iris_double_created": False},
            "teleportable": True,
        },
        {
            "id": "revelation_j29_iris_reus",
            "title": "Fin — Reus",
            "short": "Reus",
            "label": "_29_0_1_1_0_0_1_2_REVELATION",
            "category": "ending",
            "kind": "ending",
            "x": 15320,
            "y": 1490,
            "summary": "La nouvelle Iris s'éveille avec une mémoire archivée avant Kami, reconnaît la technologie de duplication et cherche Reus.",
            "choice": "Aucun : révélation finale de chapitre.",
            "consequence": "La duplication et la station du Conclave sont reliées à un projet antérieur à la prise de pouvoir de Kami.",
            "requires": ["day_29_secret_iris"],
            "required_variables": {"day_id": 29, "current_day": 29, "current_period": "Soir", "j28_secret_target": "iris", "j29_iris_double_created": True},
            "teleportable": True,
        },
        {
            "id": "day_29_secret_julian",
            "title": "Jour 29 — Le prix d'une place",
            "short": "J29",
            "label": "_29_0_1_1_0_0_1_1_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 15100,
            "y": 1110,
            "summary": "Dans la nuit, Mara, Sael et Noam rejoignent Julian pendant qu'Elias, Kael et Nyra préparent sa copie. L'original est tué ; l'après-midi, le double de Julian reçoit sa personnalité et ses souvenirs au contact d'un objet personnel.",
            "choice": "Assister aux conséquences du choix de Julian et écouter Zero.",
            "consequence": "Zero révèle l'exploitation des Éidons sur Keyper-IIB et propose à Noam de laisser son double partir sur Terre pour l'accompagner dans une mission de libération.",
            "requires": ["choice_j28_secret_julian"],
            "required_variables": {"day_id": 29, "current_day": 29, "current_period": "Nuit", "j26_camera_choice": "secret", "j26_secret_infiltration": True, "j28_secret_target": "julian", "j29_julian_original_dead": False, "j29_julian_double_awake": False, "j29_zero_offer_heard": False},
            "teleportable": True,
        },
        {
            "id": "critical_choice_j29_julian_syringe",
            "title": "CRITICAL CHOICE — Sauver Julian ?",
            "short": "CHOIX",
            "label": "_29_0_1_1_0_0_1_1_PREPARATION",
            "category": "route",
            "kind": "divergence",
            "x": 15300,
            "y": 1300,
            "summary": "Pendant que Mara et Sael sont éloignées du matériel, Noam peut tenter de saboter secrètement la seringue utilisée contre Julian.",
            "choice": "Ne rien faire ou remplacer le contenu par de l'eau sous pression d'une séquence de tracés QTE.",
            "consequence": "Le choix et la réussite des QTE sont conservés pour le jour 30 : j29_julian_syringe_choice et j29_julian_syringe_swapped. Les événements du jour 29 restent communs.",
            "requires": ["day_29_secret_julian"],
            "required_variables": {"day_id": 29, "current_day": 29, "current_period": "Nuit", "j28_secret_target": "julian", "j29_julian_syringe_choice": None},
            "teleportable": True,
        },
        {
            "id": "day_30_julian_saved",
            "title": "Jour 30 — Le prix d'une vie",
            "short": "J30",
            "label": "_30_0_1_1_0_0_1_0_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 15500,
            "y": 1670,
            "summary": "Julian, sauvé grâce au sabotage de la seringue, s'échappe du laboratoire et accuse Noam en pleine cafétéria. La présence de deux Noam déclenche une crise générale.",
            "choice": "Le sauvetage réussi de Julian entraîne automatiquement cette route, sans dernier major choice.",
            "consequence": "Iris fait confiance au double de Noam grâce à une confidence privée ; le véritable Noam est laissé dans le Conclave.",
            "requires": ["critical_choice_j29_julian_syringe"],
            "required_variables": {"day_id": 30, "current_day": 30, "current_period": "Matin", "j28_secret_target": "julian", "j29_julian_syringe_choice": "water", "j29_julian_syringe_swapped": True, "j29_julian_syringe_qte_success": True},
            "teleportable": True,
        },
        {
            "id": "j30_saved_two_noam_revealed",
            "title": "Révélation — Deux Noam devant les représentants",
            "short": "Deux Noam",
            "label": "_30_0_1_1_0_0_1_0_DEUX_NOAM",
            "category": "route",
            "kind": "event",
            "x": 15720,
            "y": 1670,
            "summary": "Julian accuse Noam d'avoir voulu le tuer. Après avoir reconnu des visages qu'il a vus morts, il provoque la panique ; le double arrive avec Iris.",
            "choice": "Iris pose une question intime que seul le double, qui l'a rencontrée la veille, connaît.",
            "consequence": "Le véritable Noam est confondu avec l'imposteur et exclu de la navette.",
            "requires": ["day_30_julian_saved"],
            "required_variables": {"day_id": 30, "current_day": 30, "j29_julian_syringe_swapped": True},
            "teleportable": True,
        },
        {
            "id": "ending_j30_julian_saved",
            "title": "Fin — Le prix d'une vie",
            "short": "Fin",
            "label": "_30_0_1_1_0_0_1_0_FIN",
            "category": "ending",
            "kind": "ending",
            "x": 15940,
            "y": 1670,
            "summary": "La navette terrestre repart sans Noam. Le double de Julian le détache et Zero les emmène tous les trois vers Keyper-IIB.",
            "choice": "Conséquence du sauvetage de Julian au jour 29.",
            "consequence": "Noam a sauvé Julian mais perd son retour auprès de Juliette ; unique conclusion de cette branche.",
            "requires": ["j30_saved_two_noam_revealed"],
            "required_variables": {"day_id": 30, "current_day": 30, "j29_julian_syringe_swapped": True, "j30_julian_saved_exposed": True, "j30_julian_saved_exiled": True},
            "teleportable": True,
        },
        {
            "id": "day_30_secret_julian",
            "title": "Jour 30 — Le dernier départ",
            "short": "J30",
            "label": "_30_0_1_1_0_0_1_1_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 15500,
            "y": 1110,
            "summary": "La navette part à 10 h. Noam retrouve son double, assiste aux ultimes préparatifs puis doit répondre à l'offre de Zero.",
            "choice": "S'il n'a pas sauvé Julian, Noam choisit entre retrouver Juliette sur Terre et accompagner Zero vers Keyper-IIB.",
            "consequence": "Le choix ultime ouvre deux fins ; la survie de Julian reste une branche distincte à développer.",
            "requires": ["day_29_secret_julian"],
            "required_variables": {"day_id": 30, "current_day": 30, "current_period": "Matin", "j28_secret_target": "julian", "j29_julian_syringe_swapped": False, "j30_secret_zero_choice": None},
            "teleportable": True,
        },
        {
            "id": "critical_choice_j30_zero",
            "title": "CRITICAL CHOICE — Accepter Zero ?",
            "short": "CHOIX",
            "label": "_30_0_1_1_0_0_1_1_CHOIX",
            "category": "route",
            "kind": "divergence",
            "x": 15700,
            "y": 1300,
            "summary": "Dans sa chambre, Noam doit choisir face à son double entre rentrer sur Terre et aider Zero sur Keyper-IIB.",
            "choice": "Refuser Zero et rentrer, ou accepter Zero et partir sur Keyper.",
            "consequence": "L'avenir de Noam, de son double et de Juliette diverge définitivement.",
            "requires": ["day_30_secret_julian"],
            "required_variables": {"day_id": 30, "current_day": 30, "current_period": "Matin", "j29_julian_syringe_swapped": False, "j30_secret_zero_choice": None},
            "teleportable": True,
        },
        {
            "id": "ending_j30_julian_return",
            "title": "Fin — Le poids du retour",
            "short": "Terre",
            "label": "_30_0_1_1_0_0_1_1_RETOUR",
            "category": "ending",
            "kind": "ending",
            "x": 15940,
            "y": 1110,
            "summary": "Noam reprend sa place dans la navette, retrouve Iris et pense au dessin de Juliette tandis qu'il quitte le Conclave.",
            "choice": "Refuser l'offre de Zero.",
            "consequence": "La fin se coupe dans la navette vers la Terre, sans épilogue terrestre.",
            "requires": ["critical_choice_j30_zero"],
            "required_variables": {"day_id": 30, "current_day": 30, "j29_julian_syringe_swapped": False, "j30_secret_zero_choice": "refuse"},
            "teleportable": True,
        },
        {
            "id": "ending_j30_julian_keyper",
            "title": "Fin — À ta place",
            "short": "Keyper",
            "label": "_30_0_1_1_0_0_1_1_KEYPER",
            "category": "ending",
            "kind": "ending",
            "x": 15940,
            "y": 1490,
            "summary": "Noam rejoint Zero dans une seconde navette en direction de Keyper, tandis que son double embarque avec Iris pour la Terre.",
            "choice": "Accepter la proposition de Zero.",
            "consequence": "La fin se coupe dans la navette vers Keyper-IIB, sans montrer l'arrivée.",
            "requires": ["critical_choice_j30_zero"],
            "required_variables": {"day_id": 30, "current_day": 30, "j29_julian_syringe_swapped": False, "j30_secret_zero_choice": "accept"},
            "teleportable": True,
        },
        {
            "id": "choice_face_camera_j26",
            "title": "Choix critique — Face caméra",
            "short": "Caméra",
            "label": "_26_0_1_1_0_0_CAMERA",
            "category": "route",
            "kind": "divergence",
            "x": 13570,
            "y": 760,
            "summary": "Noam rend ses soupçons publics devant les caméras du Conclave, en choisissant de s'en tenir aux faits ou d'accuser clairement des doubles de remplacer les représentants.",
            "choice": "Raconter les faits ou nommer explicitement l'hypothèse des doubles.",
            "consequence": "Dans les deux formulations, l'information devient mondiale et détruit l'intérêt stratégique des DG à rester discrets.",
            "requires": ["critical_choice_j26"],
            "required_variables": {"j26_camera_choice": "reveal", "j26_camera_tone": None, "j26_public_reveal": False},
            "teleportable": True,
        },
        {
            "id": "day_27_0_1_1_0_0",
            "title": "Jour 27 — Rupture",
            "short": "J27",
            "label": "_27_0_1_1_0_0_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 13950,
            "y": 930,
            "summary": "La révélation publique rend la stratégie d'infiltration inutile. Mara, Kael et Elias cessent de nier et tentent d'isoler les représentants encore humains.",
            "choice": "Rester groupés malgré l'impossibilité de savoir qui a déjà été remplacé.",
            "consequence": "Les DG passent à l'attaque ouverte. Le vote du jour se déroule malgré la fuite et la fracture du groupe.",
            "requires": ["choice_face_camera_j26"],
            "required_variables": {"day_id": 27, "current_day": 27, "current_period": "Matin", "j27_attack_started": False, "j27_vote_result": None},
            "teleportable": True,
        },
        {
            "id": "vote_detention_j27",
            "title": "Vote — Détention contestable",
            "short": "Vote J27",
            "label": "_27_0_1_1_0_0_VOTE",
            "category": "vote",
            "kind": "vote",
            "x": 14140,
            "y": 760,
            "summary": "En pleine chasse aux doubles, les représentants encore réunis votent sur le droit de connaître et contester le motif d'une privation de liberté.",
            "choice": "Maintenir le processus politique alors que le Conclave s'effondre autour d'eux.",
            "consequence": "Le texte est adopté, sans véritable célébration.",
            "requires": ["day_27_0_1_1_0_0"],
            "required_variables": {"j27_vote_result": None},
            "teleportable": True,
        },
        {
            "id": "day_28_0_1_1_0_0",
            "title": "Jour 28 — La station change de mains",
            "short": "J28",
            "label": "_28_0_1_1_0_0_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 14330,
            "y": 930,
            "summary": "Les disparitions et retours suspects se multiplient. Noam et Iris ne peuvent plus déterminer si Ryn, Tomas, Julian ou Elen sont encore les originaux.",
            "choice": "Continuer à rester ensemble et refuser les séparations.",
            "consequence": "Kami annonce le dernier vote pour 8 h au jour 30, suivi immédiatement du départ, ainsi que le remplacement des exécutions par l'effacement de mémoire.",
            "requires": ["vote_detention_j27"],
            "required_variables": {"day_id": 28, "current_day": 28, "current_period": "Matin", "j28_last_vote_announced": False},
            "teleportable": True,
        },
        {
            "id": "day_29_0_1_1_0_0",
            "title": "Jour 29 — Plus que deux",
            "short": "J29",
            "label": "_29_0_1_1_0_0_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 14710,
            "y": 930,
            "summary": "Noam et Iris pensent être les deux seuls représentants encore non remplacés. Tous les autres leur paraissent anormalement calmes et coordonnés.",
            "choice": "Se barricader ensemble dans la chambre d'Iris, dont l'aération est encore condamnée.",
            "consequence": "Les voix des anciens camarades se relaient derrière la porte pendant toute la nuit, sans parvenir à les faire sortir.",
            "requires": ["day_28_0_1_1_0_0"],
            "required_variables": {"day_id": 29, "current_day": 29, "current_period": "Matin"},
            "teleportable": True,
        },
        {
            "id": "day_30_0_1_1_0_0",
            "title": "Jour 30 — Le dernier matin",
            "short": "J30",
            "label": "_30_0_1_1_0_0_REVEIL",
            "category": "day",
            "kind": "day",
            "x": 15090,
            "y": 930,
            "summary": "Toujours barricadés, Noam et Iris participent au dernier vote. L'amendement remplaçant l'élimination par l'effacement de mémoire est adopté avant l'arrivée de la navette.",
            "choice": "Trouver un chemin vers le sas en moins de trente minutes.",
            "consequence": "Le couloir a été entièrement barricadé de l'extérieur. Il ne reste que deux options : forcer le passage ou reprendre les conduits.",
            "requires": ["day_29_0_1_1_0_0"],
            "required_variables": {"day_id": 30, "current_day": 30, "current_period": "Matin", "j30_escape_route": None, "j30_final_vote": None},
            "teleportable": True,
        },
        {
            "id": "vote_memory_j30",
            "title": "Vote — Intégrité de la mémoire",
            "short": "Vote J30",
            "label": "_30_0_1_1_0_0_VOTE",
            "category": "vote",
            "kind": "vote",
            "x": 15280,
            "y": 760,
            "summary": "Le dernier amendement remplace l'élimination par l'effacement de mémoire en cas de violation des Commandements.",
            "choice": "Le vote a lieu sans Noam et Iris, enfermés dans leur chambre.",
            "consequence": "Le texte est adopté à l'unanimité des votants. La navette est annoncée pour dans trente minutes.",
            "requires": ["day_30_0_1_1_0_0"],
            "required_variables": {"j30_final_vote": None},
            "teleportable": True,
        },
        {
            "id": "choice_escape_j30",
            "title": "CRITICAL CHOICE — Une seule issue",
            "short": "Choix final",
            "label": "_30_0_1_1_0_0_SORTIE",
            "category": "route",
            "kind": "divergence",
            "x": 15470,
            "y": 930,
            "summary": "La porte d'Iris est bloquée par une barricade construite depuis le couloir. Le temps avant le départ s'écoule.",
            "choice": "Forcer la barricade ou passer par les conduits.",
            "consequence": "Le choix détermine si Noam et Iris ratent le départ sans comprendre toute la vérité ou découvrent le secret du Polymorphe.",
            "requires": ["vote_memory_j30"],
            "required_variables": {"j30_escape_route": None},
            "teleportable": True,
        },
        {
            "id": "ending_too_late_j30",
            "title": "FIN — Destination inconnue",
            "short": "FIN 05",
            "label": "_30_0_1_1_0_0_FIN_PRODUCTION",
            "category": "ending",
            "kind": "ending",
            "x": 15850,
            "y": 820,
            "summary": "Noam et Iris tentent de dégager la barricade. Une manipulation réussie révèle les doubles dans la navette ; un échec les condamne à un départ vers une station de production.",
            "choice": "Échouer à dégager la barricade.",
            "consequence": "La navette terrestre part sans eux ; Kami leur réserve un transport vers une station de production.",
            "requires": ["choice_escape_j30"],
            "required_variables": {"j30_escape_route": "barricade", "j30_barricade_success": False},
            "teleportable": True,
        },
        {
            "id": "ending_departure_doubles_j30",
            "title": "FIN — Le départ des autres",
            "short": "FIN 06",
            "label": "_30_0_1_1_0_0_FIN_NAVETTE",
            "category": "ending",
            "kind": "ending",
            "x": 15850,
            "y": 930,
            "summary": "Noam et Iris dégagent la barricade à temps pour voir la navette partir avec des copies des représentants.",
            "choice": "Réussir les manipulations de la barricade.",
            "consequence": "Ils découvrent une copie de Noam parmi les passagers.",
            "requires": ["choice_escape_j30"],
            "required_variables": {"j30_escape_route": "barricade", "j30_barricade_success": True},
            "teleportable": True,
        },
        {
            "id": "ending_thirteenth_representative",
            "title": "FIN — Ceux qu'il veut libérer",
            "short": "FIN 07",
            "label": "_30_0_1_1_0_0_VENTILATION",
            "category": "ending",
            "kind": "ending",
            "x": 15850,
            "y": 1040,
            "summary": "En passant par les conduits, Noam et Iris découvrent les corps originaux et les indices qui révèlent la nature du Polymorphe.",
            "choice": "Passer par les conduits.",
            "consequence": "La confrontation avec le Polymorphe mène à la dernière issue de cette branche.",
            "requires": ["choice_escape_j30"],
            "required_variables": {"j30_escape_route": "ventilation"},
            "teleportable": True,
        },
        {
            "id": "ending_doppelganger_revelation",
            "title": "FIN — Derrière la grille",
            "short": "FIN",
            "label": "_20_0_1_1_IRIS_QTE_REUSSITE",
            "category": "ending",
            "kind": "ending",
            "x": 11100,
            "y": 230,
            "summary": "Noam parvient à échapper à la prise d’Iris. La confrontation dégénère et la journée se termine sur une inquiétante découverte.",
            "choice": "Réussir les quatre QTE face à Iris.",
            "consequence": "Fin gratuite du jour 20. La suite et les autres fins sont réservées à l’extension.",
            "requires": ["qte_noam_iris"],
            "required_variables": {"j20_knife_choice": "keep"},
            "teleportable": True,
        },
        {
            "id": "ending_la_peau_des_autres",
            "title": "FIN — La peau des autres",
            "short": "FIN 01",
            "label": "kd_dlc_la_peau_des_autres",
            "category": "ending",
            "kind": "ending",
            "x": 11470,
            "y": 230,
            "summary": "La confrontation du jour 20 se poursuit après la découverte derrière la grille.",
            "choice": "Continuer après la fin gratuite Derrière la grille.",
            "consequence": "Une nouvelle issue de la confrontation est révélée.",
            "requires": ["ending_doppelganger_revelation"],
            "required_variables": {"day_id": 20, "current_day": 20, "j20_knife_choice": "keep"},
            "teleportable": True,
        },
        {
            "id": "ending_echoes_ashes",
            "title": "FIN — Écho des cendres",
            "short": "FIN",
            "label": "_21_0_1_1_EPILOGUE",
            "category": "ending",
            "kind": "ending",
            "x": 11480,
            "y": 470,
            "summary": "Noam est éliminé puis remplacé par son double. La navette quitte le Conclave avec la copie de Noam parmi les représentants.",
            "choice": "Échouer à empêcher le remplacement de Noam.",
            "consequence": "Fin de la route : le double de Noam retourne sur Terre avec les survivants.",
            "requires": ["day_21_0_1_1_0"],
            "teleportable": True,
        },
        {
            "id": "debug_conclave_map",
            "title": "Debug — Carte du Conclave",
            "short": "Map",
            "label": "OPEN_CONCLAVE_MAP",
            "category": "debug",
            "kind": "debug",
            "x": 500,
            "y": 760,
            "summary": "Entrée directe vers la carte d'exploration du Conclave.",
            "choice": "Accès de test.",
            "consequence": "Réservé au mode développeur.",
            "requires": [],
            "dev_only": True,
            "teleportable": True,
        },
        # Les Dévorés — chronologie indépendante.
        {
            "id": "day_devoures_16",
            "title": "Jour 16 — Les dernières provisions",
            "short": "J16",
            "label": "devoures_j16",
            "category": "day",
            "kind": "day",
            "x": 8440,
            "y": 720,
            "summary": "L’inventaire demandé par Nyra révèle une anomalie dans les réserves.",
            "choice": "",
            "consequence": "",
            "requires": ["j15_archive_rejected"],
            "teleportable": True,
        },
        {
            "id": "day_devoures_17",
            "title": "Jour 17 — Stock zéro",
            "short": "J17",
            "label": "devoures_j17",
            "category": "day",
            "kind": "day",
            "x": 8820,
            "y": 720,
            "summary": "Le stock public est vide et la prochaine livraison est placée sous surveillance.",
            "choice": "",
            "consequence": "",
            "requires": ["day_devoures_16"],
            "teleportable": True,
        },
        {
            "id": "day_devoures_18",
            "title": "Jour 18 — L’accusation",
            "short": "J18",
            "label": "devoures_j18",
            "category": "day",
            "kind": "day",
            "x": 9200,
            "y": 720,
            "summary": "Julian interpelle Kami et le scrutin a lieu.",
            "choice": "",
            "consequence": "",
            "requires": ["day_devoures_17"],
            "teleportable": True,
        },
        {
            "id": "day_devoures_19",
            "title": "Jour 19 — La fracture",
            "short": "J19",
            "label": "devoures_j19",
            "category": "day",
            "kind": "day",
            "x": 9580,
            "y": 720,
            "summary": "La faim et la méfiance fragilisent le groupe.",
            "choice": "",
            "consequence": "",
            "requires": ["day_devoures_18"],
            "teleportable": True,
        },
        {
            "id": "day_devoures_20",
            "title": "Jour 20 — La dernière nuit",
            "short": "J20",
            "label": "devoures_j20",
            "category": "day",
            "kind": "day",
            "x": 9960,
            "y": 720,
            "summary": "La perspective du prochain ravitaillement redonne un peu d’espoir.",
            "choice": "",
            "consequence": "",
            "requires": ["day_devoures_19"],
            "teleportable": True,
        },
        {
            "id": "day_devoures_21",
            "title": "Jour 21 — La livraison fantôme",
            "short": "J21",
            "label": "devoures_j21",
            "category": "day",
            "kind": "day",
            "x": 10340,
            "y": 720,
            "summary": "Le sas affirme que la livraison a déjà eu lieu.",
            "choice": "",
            "consequence": "",
            "requires": ["day_devoures_20"],
            "teleportable": True,
        },
        {
            "id": "day_devoures_22",
            "title": "Jour 22 — Le dernier repas",
            "short": "J22",
            "label": "devoures_j22",
            "category": "day",
            "kind": "day",
            "x": 10720,
            "y": 720,
            "summary": "Noam découvre ce qu’Elen a préparé.",
            "choice": "",
            "consequence": "",
            "requires": ["day_devoures_21"],
            "teleportable": True,
        },
        {
            "id": "devoures_choice_j22",
            "title": "Choix majeur — Le repas",
            "short": "CHOIX",
            "label": "devoures_j22_repas",
            "category": "scene",
            "kind": "divergence",
            "x": 10720,
            "y": 720,
            "summary": "Prendre position face à ce qu’Elen a fait.",
            "choice": "",
            "consequence": "",
            "requires": ["day_devoures_22"],
            "teleportable": True,
        },
        {
            "id": "ending_devoures_free",
            "title": "Une place vide",
            "short": "FIN",
            "label": "devoures_ending_free",
            "category": "ending",
            "kind": "ending",
            "x": 10720,
            "y": 900,
            "summary": "La conclusion gratuite de cette chronologie.",
            "choice": "",
            "consequence": "",
            "requires": ["devoures_choice_j22"],
            "teleportable": False,
        },
        {
            "id": "day_devoures_23",
            "title": "Jour 23 — Après le repas",
            "short": "J23",
            "label": "devoures_j23",
            "category": "day",
            "kind": "day",
            "x": 11100,
            "y": 720,
            "summary": "Les décisions de Noam déterminent la réaction du groupe.",
            "choice": "",
            "consequence": "",
            "requires": ["devoures_choice_j22"],
            "teleportable": True,
            "pack": "devoures_routes",
        },
        {
            "id": "day_devoures_24",
            "title": "Jour 24 — L’ordre d’urgence",
            "short": "J24",
            "label": "devoures_j24",
            "category": "day",
            "kind": "day",
            "x": 11480,
            "y": 720,
            "summary": "Les représentants cherchent à établir des règles.",
            "choice": "",
            "consequence": "",
            "requires": ["day_devoures_23"],
            "teleportable": True,
            "pack": "devoures_routes",
        },
        {
            "id": "day_devoures_25",
            "title": "Jour 25 — Les comptes",
            "short": "J25",
            "label": "devoures_j25",
            "category": "day",
            "kind": "day",
            "x": 11860,
            "y": 720,
            "summary": "Les alliances et les accusations se multiplient.",
            "choice": "",
            "consequence": "",
            "requires": ["day_devoures_24"],
            "teleportable": True,
            "pack": "devoures_routes",
        },
        {
            "id": "day_devoures_26",
            "title": "Jour 26 — Ce que nous acceptons",
            "short": "J26",
            "label": "devoures_j26",
            "category": "day",
            "kind": "day",
            "x": 12240,
            "y": 720,
            "summary": "Une décision définit l’avenir du groupe.",
            "choice": "",
            "consequence": "",
            "requires": ["day_devoures_25"],
            "teleportable": True,
            "pack": "devoures_routes",
        },
        {
            "id": "devoures_policy_j26",
            "title": "Choix majeur — La règle commune",
            "short": "CHOIX",
            "label": "devoures_j26_policy",
            "category": "scene",
            "kind": "divergence",
            "x": 12240,
            "y": 720,
            "summary": "Choisir les règles que le groupe accepte de suivre.",
            "choice": "",
            "consequence": "",
            "requires": ["day_devoures_26"],
            "teleportable": True,
            "pack": "devoures_routes",
        },
        {
            "id": "day_devoures_27",
            "title": "Jour 27 — À la veille du ravitaillement",
            "short": "J27",
            "label": "devoures_j27",
            "category": "day",
            "kind": "day",
            "x": 12620,
            "y": 720,
            "summary": "Les représentants s’organisent avant le retour de la nourriture.",
            "choice": "",
            "consequence": "",
            "requires": ["devoures_policy_j26"],
            "teleportable": True,
            "pack": "devoures_routes",
        },
        {
            "id": "day_devoures_28",
            "title": "Jour 28 — Le ravitaillement",
            "short": "J28",
            "label": "devoures_j28",
            "category": "day",
            "kind": "day",
            "x": 13000,
            "y": 720,
            "summary": "Les réserves reviennent, mais les conflits ne disparaissent pas.",
            "choice": "",
            "consequence": "",
            "requires": ["day_devoures_27"],
            "teleportable": True,
            "pack": "devoures_routes",
        },
        {
            "id": "day_devoures_29",
            "title": "Jour 29 — Les registres",
            "short": "J29",
            "label": "devoures_j29",
            "category": "day",
            "kind": "day",
            "x": 13380,
            "y": 720,
            "summary": "Le groupe doit rendre compte de ses décisions.",
            "choice": "",
            "consequence": "",
            "requires": ["day_devoures_28"],
            "teleportable": True,
            "pack": "devoures_routes",
        },
        {
            "id": "day_devoures_30",
            "title": "Jour 30 — Le retour",
            "short": "J30",
            "label": "devoures_j30",
            "category": "day",
            "kind": "day",
            "x": 13760,
            "y": 720,
            "summary": "Le Conclave arrive au terme de sa mission.",
            "choice": "",
            "consequence": "",
            "requires": ["day_devoures_29"],
            "teleportable": True,
            "pack": "devoures_routes",
        },
        {
            "id": "ending_devoures_collectif",
            "title": "Les chaises vides",
            "short": "FIN",
            "label": "devoures_final_collectif",
            "category": "ending",
            "kind": "ending",
            "x": 13760,
            "y": 720,
            "summary": "Une conclusion de la chronologie.",
            "choice": "",
            "consequence": "",
            "requires": ["day_devoures_30"],
            "teleportable": False,
            "pack": "devoures_routes",
        },
        {
            "id": "ending_devoures_autorite",
            "title": "Le registre des vivants",
            "short": "FIN",
            "label": "devoures_final_autorite",
            "category": "ending",
            "kind": "ending",
            "x": 13760,
            "y": 930,
            "summary": "Une conclusion de la chronologie.",
            "choice": "",
            "consequence": "",
            "requires": ["day_devoures_30"],
            "teleportable": False,
            "pack": "devoures_routes",
        },
        {
            "id": "ending_devoures_rupture",
            "title": "Sans porte-parole",
            "short": "FIN",
            "label": "devoures_final_rupture",
            "category": "ending",
            "kind": "ending",
            "x": 13760,
            "y": 1140,
            "summary": "Une conclusion de la chronologie.",
            "choice": "",
            "consequence": "",
            "requires": ["day_devoures_30"],
            "teleportable": False,
            "pack": "devoures_routes",
        },
    ]

    # Placement automatique : les x/y inscrits dans la liste sont des indices
    # d'ordre et de voie narrative, jamais des coordonnées finales à maintenir.
    # Chaque journée reçoit une colonne élargie suivant ses embranchements.
    def roadmap_is_major_event(node):
        title = node.get("title", "").lower()
        label = node.get("label", "").upper()
        return bool(node.get("kind") == "vote"
                    or title.startswith(("critical choice", "choix critique", "débat"))
                    or "DEBAT" in label
                    or node.get("id") in ("choice_day1_door", "split_day_5", "split_noam_iris", "j15_kael_route"))

    def roadmap_auto_layout(nodes):
        import re

        by_id = {node["id"]: node for node in nodes}
        initial = {node["id"]: (node["x"], node["y"]) for node in nodes}
        days = {}
        resolving = set()

        def day_for(node_id):
            if node_id in days:
                return days[node_id]
            if node_id in resolving:
                return None
            node = by_id[node_id]
            match = re.match(r"^J([0-9]+)$", str(node.get("short", "")))
            if match and (node.get("kind") == "day" or node.get("category") == "day"):
                day = int(match.group(1))
                days[node_id] = day
                return day
            resolving.add(node_id)
            parent_days = [day_for(parent) for parent in node.get("requires", []) if parent in by_id]
            resolving.remove(node_id)
            parent_days = [value for value in parent_days if value is not None]
            if parent_days:
                day = max(parent_days)
            else:
                anchors = [(abs(initial[node_id][0] - initial[other["id"]][0]),
                            int(re.match(r"^J([0-9]+)$", other["short"]).group(1)))
                           for other in nodes
                           if (other.get("kind") == "day" or other.get("category") == "day") and re.match(r"^J([0-9]+)$", str(other.get("short", "")))]
                day = min(anchors)[1] if anchors else 0
            days[node_id] = day
            return day

        for node in nodes:
            day_for(node["id"])

        # Rang topologique à l'intérieur d'un jour : une bifurcation passe
        # toujours à droite de son choix, sans chevaucher le jour suivant.
        ranks = {}
        visiting = set()

        def rank_for(node_id):
            if node_id in ranks:
                return ranks[node_id]
            if node_id in visiting:
                return 0
            visiting.add(node_id)
            parents = [parent for parent in by_id[node_id].get("requires", [])
                       if parent in by_id and days[parent] == days[node_id]]
            # Every same-day event advances horizontally, including choices.
            rank = max((rank_for(parent) + 1 for parent in parents), default=0)
            visiting.remove(node_id)
            ranks[node_id] = rank
            return rank

        for node in nodes:
            rank_for(node["id"])

        by_day = {}
        for node in nodes:
            by_day.setdefault(days[node["id"]], []).append(node)

        next_x = 120
        for day in sorted(by_day):
            items = by_day[day]
            max_rank = max(ranks[node["id"]] for node in items)
            for rank in range(max_rank + 1):
                column = sorted(
                    (node for node in items if ranks[node["id"]] == rank),
                    key=lambda node: (initial[node["id"]][1], initial[node["id"]][0], node["id"])
                )
                occupied = []
                # Main choices and debates have priority over side branches.
                column.sort(key=lambda node: (not roadmap_is_major_event(node), initial[node["id"]][1], node["id"]))
                for node in column:
                    preferred_y = max(90, initial[node["id"]][1])
                    parents = [by_id[p] for p in node.get("requires", [])
                               if p in by_id and days[p] == day and ranks[p] < rank]
                    if roadmap_is_major_event(node) and parents:
                        preferred_y = parents[0]["y"]
                    # Preserve branch lanes; search nearest free lane without
                    # displacing an already aligned main event.
                    y = preferred_y
                    while any(abs(y - other_y) < 172 for other_y in occupied):
                        y += 172
                    node["x"] = next_x + rank * 370
                    node["y"] = y
                    occupied.append(y)
            next_x += (max_rank + 1) * 370 + 55


    # ROADMAP_NODES is populated above; layout once before its lookup index.
    # The structural node IDs and dependency edges remain unchanged.
    # Les coordonnées historiques servent uniquement à ordonner les branches.
    # Le moteur fragmenté calcule les positions locales à la demande.

    ROADMAP_NODE_BY_ID = {node["id"]: node for node in ROADMAP_NODES}

    def roadmap_ancestry(node_id):
        """Collect ancestors of a selected narrative node."""
        visited = set()
        def visit(candidate):
            if candidate in visited:
                return
            visited.add(candidate)
            found = ROADMAP_NODE_BY_ID.get(candidate)
            if found:
                for parent in found.get("requires", []):
                    visit(parent)
        if node_id:
            visit(node_id)
        return visited

    def roadmap_node(node_id):
        return ROADMAP_NODE_BY_ID.get(node_id)

    def roadmap_nodes_for_category(category):
        if category in (None, "all"):
            return list(ROADMAP_NODES)
        return [node for node in ROADMAP_NODES if node.get("category") == category]

    def roadmap_unlock(node_id, set_current=True):
        if node_id not in ROADMAP_NODE_BY_ID:
            renpy.notify("Roadmap: nœud inconnu - %s" % node_id)
            return
        if node_id not in store.roadmap_unlocked_nodes:
            store.roadmap_unlocked_nodes.append(node_id)
        if node_id not in store.roadmap_discovered_nodes:
            store.roadmap_discovered_nodes.append(node_id)
        kd_evolution_remember_node(node_id)
        if set_current:
            store.roadmap_current_node = node_id
        renpy.restart_interaction()

    def roadmap_complete(node_id):
        roadmap_unlock(node_id, set_current=False)
        if node_id not in store.roadmap_completed_nodes:
            store.roadmap_completed_nodes.append(node_id)
        renpy.restart_interaction()

    def roadmap_set_current(node_id, record_state=True):
        if node_id in ROADMAP_NODE_BY_ID:
            if record_state:
                roadmap_capture_devoures_state(node_id)
            roadmap_unlock(node_id, set_current=False)
            store.roadmap_current_node = node_id
            renpy.restart_interaction()

    def roadmap_is_devoures_node(node_id):
        return node_id.startswith("day_devoures_") or node_id in ("devoures_choice_j22", "devoures_policy_j26")

    KD_DEVOUR_REPLAY_FIELDS = (
        "j15_vote_choice", "j15_vote_refuted", "j15_vote_shared_provisions",
        "devoures_provisions", "devoures_reported_provisions", "devoures_choice",
        "devoures_policy", "devoures_j24_vote_for", "devoures_j24_record",
        "devoures_j25_witness",
    )

    def roadmap_capture_devoures_state(node_id):
        if not roadmap_is_devoures_node(node_id) or store.roadmap_dev_mode:
            return
        states = dict(persistent.kd_devoures_roadmap_states or {})
        state = {key: getattr(store, key) for key in KD_DEVOUR_REPLAY_FIELDS if hasattr(store, key)}
        if states.get(node_id) != state:
            states[node_id] = state
            persistent.kd_devoures_roadmap_states = states
            renpy.save_persistent()

    def roadmap_prepare_devoures_state(node_id):
        # Clean jumps recreate all defaults; never carry over the other timeline.
        node = ROADMAP_NODE_BY_ID[node_id]
        day = int(node_id.rsplit("_", 1)[-1].lstrip("j"))
        store.day_id = store.current_day = day
        store.current_period = "Matin" if node.get("kind") == "day" else ("Soir" if day == 22 else "Après-midi")
        store.j15_archives_open = False
        store.amendement_passe = False
        store.j15_vote_completed = True
        store.cafeteria_food_level = "low" if day == 16 or day >= 29 else "empty"
        # Fallback for pre-patch saves: coherent stocks, without claiming to
        # reconstruct choices which were not saved. DLC choices are asked below.
        store.j15_vote_choice = "abstention"
        store.devoures_provisions = {16: 6, 17: 6, 18: 5, 19: 4}.get(day, 0)
        state = (persistent.kd_devoures_roadmap_states or {}).get(node_id, {})
        for key in KD_DEVOUR_REPLAY_FIELDS:
            if key in state and hasattr(store, key):
                setattr(store, key, state[key])
        store.kd_roadmap_needs_meal_choice = day >= 23 and store.devoures_choice not in ("denoncer", "proteger", "manger")
        store.kd_roadmap_needs_policy_choice = day >= 27 and not state

    def roadmap_label_seen(node):
        label = node.get("label")
        return bool(label and (renpy.seen_label(label) or (
            label == "_8_0_1_REVEIL_CHAMBRE" and renpy.seen_label("_8_1_0_0_CANON")
        )))

    def roadmap_is_discovered(node):
        node_id = node["id"]
        return (
            store.roadmap_dev_mode
            or node_id in store.roadmap_unlocked_nodes
            or node_id in store.roadmap_discovered_nodes
            or roadmap_label_seen(node)
            or ((roadmap_is_devoures_node(node_id) or node_id in ("critical_choice_j15_vote", "j15_archive_debate", "j15_archive_rejected", "j15_kael_route"))
                and node_id in (persistent.kd_evolution_seen_nodes or []))
        )

    def roadmap_required_met(node):
        if store.roadmap_dev_mode:
            return True
        for requirement in node.get("requires", []):
            req_node = ROADMAP_NODE_BY_ID.get(requirement)
            if not req_node:
                return False
            if not roadmap_is_discovered(req_node):
                return False
        return True

    def roadmap_should_show(node):
        if node.get("pack") and not kd_dlc_unlocked(node["pack"]):
            return False
        if node.get("hidden_until_discovered") and not roadmap_is_discovered(node):
            return False
        if node.get("dev_only") and not store.roadmap_dev_mode:
            return False
        # Ne jamais montrer les descriptions des routes DLC dans l'édition gratuite,
        # même avec un nœud déjà découvert via une ancienne sauvegarde.
        if not kd_dlc_unlocked("doppelganger_routes"):
            label = node.get("label", "") or ""
            if label == "kd_dlc_la_peau_des_autres":
                return False
            if label.startswith(("_21_0_1_1", "_22_0_1_1", "_23_0_1_1",
                                 "_24_0_1_1", "_25_0_1_1", "_26_0_1_1",
                                 "_27_0_1_1", "_28_0_1_1", "_29_0_1_1",
                                 "_30_0_1_1")):
                return False
            if label.startswith(("_20_0_1_1_LACHER", "_20_0_1_1_KAEL_",
                                 "_20_0_1_1_IRIS_QTE_ECHEC")):
                return False
        if node.get("kind") == "day" or node.get("category") == "day":
            return True
        return True

    def roadmap_status(node):
        node_id = node["id"]
        if node.get("dev_only") and not store.roadmap_dev_mode:
            return "hidden"
        ending = kd_ending_by_node(node_id)
        if ending:
            return "done" if kd_ending_known(ending["id"]) else "unknown"
        if store.roadmap_current_node == node_id:
            return "current"
        if node_id in store.roadmap_completed_nodes or roadmap_label_seen(node):
            return "done"
        if roadmap_is_discovered(node):
            return "available"
        if roadmap_required_met(node):
            return "locked"
        return "unknown"

    def roadmap_status_label(node):
        if kd_evolution_pending(node) and not store.roadmap_dev_mode:
            return kd_evo("upcoming")
        status = roadmap_status(node)
        if roadmap_is_ending(node):
            return kd_tr({
                "current": "Fin en cours",
                "done": "Fin découverte",
                "available": "Fin accessible",
                "locked": "Fin non découverte",
                "unknown": "Fin non découverte",
                "hidden": "Accès refusé par Kami",
            }.get(status, "Fin"))
        return kd_tr({
            "current": "En cours",
            "done": "Terminé",
            "available": "Accès autorisé",
            "locked": "Nœud narratif verrouillé",
            "unknown": "Données non découvertes",
            "hidden": "Accès refusé par Kami",
        }.get(status, "Statut inconnu"))

    def roadmap_can_teleport(node):
        if not node or not roadmap_should_show(node) or not node.get("teleportable", False):
            return False
        if not store.roadmap_dev_mode and (kd_evolution_pending(node) or kd_ending_by_node(node["id"])):
            return False
        label = node.get("label")
        if not label or not renpy.has_label(label):
            return False
        if store.roadmap_dev_mode:
            return True
        return roadmap_is_discovered(node)

    def roadmap_visual_kind(node):
        if not store.roadmap_dev_mode and kd_evolution_pending(node):
            return "locked"
        status = roadmap_status(node)
        if status in ("locked", "unknown"):
            return status
        if roadmap_is_ending(node):
            return "ending"
        if status == "current":
            return "current"
        if status == "done":
            return "done"
        return node.get("kind", "day")

    def roadmap_node_bg(node, hover=False):
        kind = roadmap_visual_kind(node)
        table = {
            "current": "gui/roadmap/nodes/roadmap_node_current.png",
            "done": "gui/roadmap/nodes/roadmap_node_done.png",
            "locked": "gui/roadmap/nodes/roadmap_node_locked.png",
            "unknown": "gui/roadmap/nodes/roadmap_node_unknown.png",
            "vote": "gui/roadmap/nodes/roadmap_node_vote_hover.png" if hover else "gui/roadmap/nodes/roadmap_node_vote_idle.png",
            "route": "gui/roadmap/nodes/roadmap_node_route_hover.png" if hover else "gui/roadmap/nodes/roadmap_node_route_idle.png",
            "divergence": "gui/roadmap/nodes/roadmap_node_divergence.png",
            "ending": "gui/roadmap/nodes/roadmap_node_divergence.png",
            "debug": "gui/roadmap/nodes/roadmap_node_route_hover.png" if hover else "gui/roadmap/nodes/roadmap_node_route_idle.png",
        }
        return table.get(kind, "gui/roadmap/nodes/roadmap_node_main_hover.png" if hover else "gui/roadmap/nodes/roadmap_node_main_idle.png")

    def roadmap_icon(node):
        kind = node.get("kind", "day")
        if roadmap_status(node) in ("locked", "unknown") or (not store.roadmap_dev_mode and kd_evolution_pending(node)):
            return "gui/roadmap/icons/roadmap_icon_locked.png"
        return {
            "day": "gui/roadmap/icons/roadmap_icon_day.png",
            "vote": "gui/roadmap/icons/roadmap_icon_vote.png",
            "route": "gui/roadmap/icons/roadmap_icon_route.png",
            "divergence": "gui/roadmap/icons/roadmap_icon_choice.png",
            "scene": "gui/roadmap/icons/roadmap_icon_scene.png",
            "ending": "gui/roadmap/icons/roadmap_icon_kami.png",
            "debug": "gui/roadmap/icons/roadmap_icon_kami.png",
        }.get(kind, "gui/roadmap/icons/roadmap_icon_scene.png")

    def roadmap_is_redacted(node):
        return bool(
            node
            and not store.roadmap_dev_mode
            and (roadmap_status(node) in ("locked", "unknown") or kd_evolution_pending(node))
        )

    def roadmap_display_title(node):
        if roadmap_is_redacted(node):
            return kd_tr("Données non découvertes")
        ending = kd_ending_by_node(node["id"])
        if ending:
            return kd_ending_title(ending)
        return kd_tr(node.get("title", node["id"]))

    def roadmap_card_title(node):
        """Use a compact title within a small node, not the full description."""
        title = roadmap_display_title(node)
        if roadmap_is_redacted(node):
            return title
        import re
        return re.sub(r"^(?:Jour\s+\d+|CRITICAL CHOICE|Divergence|FIN)\s*[—–-]\s*", "", title)

    def roadmap_display_summary(node):
        if roadmap_is_redacted(node):
            return kd_tr("Kami refuse l'accès à ce fragment. Continuez la chronologie pour l'identifier.")
        return kd_tr(node.get("summary", "Résumé à compléter."))

    def roadmap_edge_status(source_id, target_id):
        source = ROADMAP_NODE_BY_ID.get(source_id)
        target = ROADMAP_NODE_BY_ID.get(target_id)
        if not source or not target:
            return "locked"
        if roadmap_status(target) in ("unknown", "locked"):
            return "locked"
        if roadmap_is_day(source) and roadmap_is_day(target):
            if target.get("y", 0) > source.get("y", 0) + 40:
                return "alt"
            if target.get("y", 0) < source.get("y", 0) - 40:
                return "vote"
        if target.get("kind") == "ending":
            return "ending"
        if target.get("kind") == "divergence":
            return "alt"
        if target.get("kind") == "route":
            return "alt"
        if target.get("kind") == "vote":
            return "vote"
        return "active"

    def roadmap_is_day(node):
        return bool(node and (node.get("kind") == "day" or node.get("category") == "day"))

    def roadmap_is_ending(node):
        return bool(node and (node.get("kind") == "ending" or node.get("category") == "ending"))

    def roadmap_is_divergence(node):
        return bool(node and node.get("kind") == "divergence")

    def roadmap_is_timeline_node(node):
        return bool(node and (roadmap_is_day(node) or roadmap_is_ending(node) or roadmap_is_divergence(node) or roadmap_is_major_event(node)))

    def roadmap_timeline_predecessors(node):
        """Return the nearest visible roadmap nodes behind a node, skipping hidden technical nodes."""
        result = []
        visited = set()

        def visit(node_id):
            if node_id in visited:
                return
            visited.add(node_id)
            candidate = ROADMAP_NODE_BY_ID.get(node_id)
            if not candidate:
                return
            if roadmap_is_timeline_node(candidate):
                if candidate["id"] not in result:
                    result.append(candidate["id"])
                return
            for requirement in candidate.get("requires", []):
                visit(requirement)

        for requirement in node.get("requires", []):
            visit(requirement)
        return result

    def roadmap_day_bands(nodes):
        """One adaptive vertical column per narrative day, even with multiple branches."""
        import re
        day_starts = {}
        for node in nodes:
            if not roadmap_is_day(node):
                continue
            match = re.match(r"^J(\d+)$", str(node.get("short", "")))
            if match:
                day = int(match.group(1))
                day_starts[day] = min(day_starts.get(day, node["x"]), node["x"])
        ordered = sorted(day_starts.items(), key=lambda pair: pair[1])
        result = []
        # Extend the final day through its choices and endings.
        final_right = max((node["x"] + 310 for node in nodes), default=0) + 45
        for index, (day, start) in enumerate(ordered):
            left = start - 36
            right = (ordered[index + 1][1] - 36
                     if index + 1 < len(ordered)
                     else max(start + 380, final_right))
            if right > left:
                result.append({"day": day, "x": left, "width": right - left})
        return result

    def roadmap_map_size(nodes=None):
        nodes = list(nodes) if nodes is not None else [node for node in ROADMAP_NODES if roadmap_is_timeline_node(node)]
        if not nodes:
            return 1280, 800
        max_x = max([node["x"] for node in nodes]) + 390
        max_y = max([node["y"] for node in nodes]) + 190
        return max(1280, max_x), max(800, max_y)

    def roadmap_fit_zoom(nodes=None, view_w=1280, view_h=800):
        map_w, map_h = roadmap_map_size(nodes)
        return max(0.12, min(0.78, min(
            float(view_w - 56) / float(map_w),
            float(view_h - 56) / float(map_h),
        )))

    def roadmap_apply_node_setup(node_id):
        node = ROADMAP_NODE_BY_ID.get(node_id)
        if not node:
            return
        # Une téléportation dans une journée descendante de J6_0_1 saute
        # son label de réveil : reconstruire ici l'accessoire d'Elias depuis
        # les dépendances effectives de la roadmap, pas depuis le numéro du jour.
        store.elias_cafe_harness_enabled = "day_6_incident" in roadmap_ancestry(node_id)
        for var_name, var_value in node.get("required_variables", {}).items():
            setattr(store, var_name, var_value)
        setup_label = node.get("setup")
        if setup_label and renpy.has_label(setup_label):
            renpy.call_in_new_context(setup_label)

    def roadmap_queue_clean_jump(node_id):
        """
        A roadmap teleport begins a NEW playthrough at the selected node.
        A normal jump retains all variables from the previous timeline.
        Save only roadmap progress and the destination across a full restart.
        """
        node = ROADMAP_NODE_BY_ID.get(node_id)
        if not roadmap_can_teleport(node):
            renpy.notify("Roadmap: destination invalide.")
            return
        label = node.get("label")
        if not label or not renpy.has_label(label):
            renpy.notify("Roadmap: label introuvable - %s" % label)
            return

        # persistent is only a transport envelope, cleared at the next start.
        persistent.kd_roadmap_transfer = {
            "target": node_id,
            "unlocked": list(store.roadmap_unlocked_nodes),
            "discovered": list(store.roadmap_discovered_nodes),
            "completed": list(store.roadmap_completed_nodes),
            "dev_mode": bool(store.roadmap_dev_mode),
        }
        renpy.save_persistent()
        # Crucial: reset every default variable, not only the few in
        # required_variables. Also removes stale outfit locks and flags.
        renpy.full_restart(transition=None)

    def roadmap_restore_clean_jump():
        """Called from start, after the store has been recreated."""
        transfer = getattr(persistent, "kd_roadmap_transfer", None)
        if not isinstance(transfer, dict):
            return None

        # Consume the request first to avoid an accidental repeat after a crash.
        persistent.kd_roadmap_transfer = None
        renpy.save_persistent()
        node_id = transfer.get("target")
        node = ROADMAP_NODE_BY_ID.get(node_id)
        if not node or not roadmap_should_show(node) or not renpy.has_label(node.get("label", "")):
            return None

        store.roadmap_unlocked_nodes = list(transfer.get("unlocked", []))
        store.roadmap_discovered_nodes = list(transfer.get("discovered", []))
        store.roadmap_completed_nodes = list(transfer.get("completed", []))
        store.roadmap_dev_mode = bool(transfer.get("dev_mode", False))
        roadmap_apply_node_setup(node_id)
        if roadmap_is_devoures_node(node_id):
            roadmap_prepare_devoures_state(node_id)
        roadmap_set_current(node_id, record_state=False)

        # Node-specific story setup: important when jumping directly into
        # a mid-J20 label (which bypasses the beginning of the day).
        # Determine the target's day and route even for mid-day nodes with
        # no required_variables (e.g. the J20 knife confrontation).
        label = node["label"]
        import re
        match = re.match(r"^_(\d+)_", label)
        if match:
            target_day = int(match.group(1))
            store.current_day = target_day
            store.day_id = target_day
        route_dg = (
            label.startswith("_20_0_1_1_")
            or label.startswith(tuple("_%d_0_1_1_0" % day for day in range(21, 31)))
        )
        store.mara_dg_body_locked = bool(route_dg)
        if node_id == "choice_day1_door":
            return "roadmap_resume_day1_door"
        if node_id == "debate_phase_1":
            return "roadmap_resume_day3_debate"
        if node_id == "split_day_5":
            return "roadmap_resume_day5_choice"
        if node_id == "critical_choice_j15_vote":
            return "roadmap_resume_j15_choice"
        if node_id == "j15_kael_route":
            return "roadmap_resume_j15_kael"
        if node_id == "j15_archive_debate":
            return "roadmap_resume_j15_debate"
        if node_id == "j15_archive_rejected":
            return "roadmap_resume_j15_ballot"
        if roadmap_is_devoures_node(node_id):
            store.kd_roadmap_devoures_target = "roadmap_resume_devoures_policy" if node_id == "devoures_policy_j26" else label
            return "roadmap_resume_devoures"
        return label

    def roadmap_jump_to_node(node_id):
        roadmap_queue_clean_jump(node_id)

    def roadmap_latest_node_id():
        if roadmap_is_day(ROADMAP_NODE_BY_ID.get(store.roadmap_current_node)):
            return store.roadmap_current_node
        discovered = [node["id"] for node in ROADMAP_NODES if roadmap_is_day(node) and roadmap_is_discovered(node)]
        return discovered[-1] if discovered else "day_0"

    def roadmap_focus_initial(node_id, axis, zoom=1.0, nodes=None):
        node = ROADMAP_NODE_BY_ID.get(node_id)
        if not node:
            return 0.0
        map_w, map_h = roadmap_map_size(nodes)
        if axis == "x":
            value = (node["x"] * zoom - 760.0) / max(1.0, map_w * zoom - 1180.0)
        else:
            value = (node["y"] * zoom - 360.0) / max(1.0, map_h * zoom - 620.0)
        return min(1.0, max(0.0, value))

    def roadmap_selected_or_latest(selected_id):
        if roadmap_is_timeline_node(ROADMAP_NODE_BY_ID.get(selected_id)):
            return selected_id
        return roadmap_latest_node_id()

transform roadmap_scan_sweep:
    alpha 0.18
    yoffset -1080
    linear 8.0 yoffset 1080
    repeat

transform roadmap_soft_pulse:
    alpha 0.72
    linear 1.6 alpha 1.0
    linear 1.6 alpha 0.72
    repeat

# Rebuild the scene after the clean restart before entering mid-day labels.
label roadmap_resume_day1_door:
    scene bg_conclave at adaptive_fullscreen
    play music "music/bgm_calm_not_peace.mp3" fadein 0.4
    $ day1_group_reaction()
    jump _1_CHOICE

label roadmap_resume_day3_debate:
    $ current_period = "Après-midi"
    $ cafeteria_food_level = "medium"
    $ noam_has_juliette_drawing = True
    $ day3_vote_bootstrap()
    scene bg_conclave at adaptive_fullscreen
    play music "music/bgm_system_override.mp3" fadein 0.4
    jump _3_DEBAT1_PHASE1

label roadmap_resume_day5_choice:
    $ current_period = "Après-midi"
    scene couloir_dortoir at adaptive_fullscreen
    play music "music/bgm_world_decline.mp3" fadein 0.4
    jump _5_0_CRITICAL_CHOICE

label roadmap_perform_teleport:
    $ quick_menu = True
    $ quick_menu_open = False
    $ _roadmap_target = roadmap_target_node_id
    if _roadmap_target:
        $ roadmap_target_node_id = None
        $ roadmap_queue_clean_jump(_roadmap_target)
    return

# After full_restart Ren'Py normally shows the main menu. For a queued
# roadmap transfer we press the normal Start action automatically, so that
# Ren'Py creates a fresh game context before restoring the destination.
label before_main_menu:
    if getattr(persistent, "kd_roadmap_transfer", None):
        $ renpy.run(Start())
    $ kd_evolution_refresh_catalog()
    return

################################################################################
## Écran principal
################################################################################

screen roadmap_legend_item(color_value, label_value):
    hbox:
        spacing 8
        add Solid(color_value) xsize 28 ysize 3 yalign 0.5
        text kd_tr(label_value) style "roadmap_legend_text"

screen roadmap_node_details(node):
    frame:
        xsize 500
        ysize 838
        background Solid("#122235")
        padding (28, 26)

        if node:
            viewport:
                xsize 444
                ysize 782
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 14
                    $ detail_info = kd_rm_node_info(node["id"])
                    hbox:
                        spacing 14
                        add Transform(kd_rm_icon(detail_info), xysize=(48,48), matrixcolor=TintMatrix(detail_info["color"]))
                        text detail_info["code"] size 34 color detail_info["color"] font kd_rm_font(True) yalign .5
                    add Solid(detail_info["color"], xsize=420, ysize=3)
                    text roadmap_display_title(node) style "roadmap_details_title_text" font kd_rm_font(True) size 36
                    text roadmap_status_label(node) style "roadmap_status_text" font kd_rm_font() color detail_info["color"]
                    if kd_evolution_pending(node) and not roadmap_dev_mode:
                        text kd_evo("unreleased") style "roadmap_body_text"
                    add Solid("#3a9fca66") xsize 444 ysize 1

                    text roadmap_display_summary(node) style "roadmap_body_text" font kd_rm_font() size 25

                    if not roadmap_is_redacted(node) and node.get("choice"):
                        text kd_tr("Décision / enjeu") style "roadmap_section_text"
                        text kd_tr(node["choice"]) style "roadmap_body_text"
                    if not roadmap_is_redacted(node) and node.get("consequence"):
                        text kd_tr("Conséquence") style "roadmap_section_text"
                        text kd_tr(node["consequence"]) style "roadmap_body_text"

                    null height 8

                    $ registered_ending = kd_ending_by_node(node["id"])
                    $ resume_key = kd_rm_checkpoint_for(node["id"])
                    if registered_ending and kd_ending_known(registered_ending["id"]):
                        textbutton kd_ending_ui("replay"):
                            style "roadmap_action_button"
                            sensitive kd_ending_has_checkpoint("replay_" + registered_ending["id"])
                            action kd_ending_load_action("replay_" + registered_ending["id"])
                        textbutton kd_ending_ui("branch"):
                            style "roadmap_action_button"
                            sensitive kd_ending_has_checkpoint(registered_ending["choice"])
                            action kd_ending_load_action(registered_ending["choice"])
                    elif resume_key and kd_ending_has_checkpoint(resume_key):
                        textbutton kd_ending_ui("branch"):
                            style "roadmap_action_button"
                            action kd_ending_load_action(resume_key)
                    if roadmap_can_teleport(node):
                        textbutton ("Rejouer le choix / débat" if roadmap_is_major_event(node) else "Rejoindre cette séquence"):
                            style "roadmap_action_button"
                            action [
                                Hide("roadmap_menu"),
                                Function(roadmap_jump_to_node, node["id"]),
                            ]
                    elif not (registered_ending and kd_ending_known(registered_ending["id"])) and not (resume_key and kd_ending_has_checkpoint(resume_key)):
                        textbutton "Accès refusé par Kami":
                            style "roadmap_action_button"
                            sensitive False

                    if roadmap_dev_mode:
                        text node["id"] style "roadmap_code_text"
                        text (node.get("label") or "") style "roadmap_code_text"
                    textbutton kd_rm_text("clear"):
                        style "roadmap_action_button"
                        action Function(kd_rm_select, None)
        else:
            vbox:
                spacing 18
                text "Aucune séquence sélectionnée" style "roadmap_details_title_text"
                text "Sélectionnez une journée ou une fin pour consulter ses archives et rejoindre cette séquence." style "roadmap_body_text"

################################################################################
## Styles
################################################################################

style roadmap_title_text:
    font "fonts/Rajdhani-SemiBold.ttf"
    size 46
    color "#dff2ff"
    outlines [(1, "#071018", 0, 0)]

style roadmap_meta_text:
    font "fonts/Barlow-Light.ttf"
    size 20
    color "#5cd3ff"

style roadmap_filter_button is button:
    background Solid("#071723aa")
    hover_background Solid("#0c2b3dcc")
    selected_background Solid("#123d55dd")
    padding (18, 8, 18, 8)

style roadmap_filter_button_text is button_text:
    font "fonts/Rajdhani-SemiBold.ttf"
    size 19
    color "#75a9bd"
    hover_color "#dff2ff"
    selected_color "#5cd3ff"

style roadmap_small_button is button:
    background Frame("gui/roadmap/buttons/roadmap_button_idle.png", 12, 12)
    hover_background Frame("gui/roadmap/buttons/roadmap_button_hover.png", 12, 12)
    insensitive_background Frame("gui/roadmap/buttons/roadmap_button_disabled.png", 12, 12)
    xsize 170
    ysize 46
    padding (14, 5, 14, 5)

style roadmap_small_button_text is button_text:
    font "fonts/Rajdhani-SemiBold.ttf"
    size 20
    color "#8ab8d0"
    hover_color "#dff2ff"
    insensitive_color "#4a5a64"
    xalign 0.5

style roadmap_node_code_text:
    font "fonts/Rajdhani-SemiBold.ttf"
    size 18
    color "#5cd3ff"

style roadmap_node_title_text:
    font "fonts/Barlow-Light.ttf"
    color "#d8eef6"
    line_spacing 0

style roadmap_details_title_text:
    font "fonts/Rajdhani-SemiBold.ttf"
    size 34
    color "#dff2ff"

style roadmap_status_text:
    font "fonts/Rajdhani-SemiBold.ttf"
    size 24
    color "#5cd3ff"

style roadmap_section_text:
    font "fonts/Rajdhani-SemiBold.ttf"
    size 22
    color "#d6b15f"

style roadmap_body_text:
    font "fonts/Barlow-Light.ttf"
    size 22
    color "#9db8c6"
    line_spacing 3

style roadmap_code_text:
    font "DejaVuSansMono.ttf"
    size 18
    color "#8eeaff"

style roadmap_action_button is button:
    background Frame("gui/roadmap/buttons/roadmap_button_idle.png", 12, 12)
    hover_background Frame("gui/roadmap/buttons/roadmap_button_hover.png", 12, 12)
    insensitive_background Frame("gui/roadmap/buttons/roadmap_button_disabled.png", 12, 12)
    xfill True
    ysize 54
    padding (18, 8, 18, 8)

style roadmap_action_button_text is button_text:
    font "fonts/Rajdhani-SemiBold.ttf"
    size 23
    color "#8ab8d0"
    hover_color "#dff2ff"
    insensitive_color "#51616b"
    xalign 0.5

style roadmap_list_button is button:
    background Solid("#081822aa")
    hover_background Solid("#10334acc")
    selected_background Solid("#164865dd")
    xfill True
    ysize 48
    padding (14, 6, 14, 6)

style roadmap_list_button_text is button_text:
    font "fonts/Rajdhani-SemiBold.ttf"
    size 22
    color "#80a9bb"
    hover_color "#dff2ff"
    selected_color "#5cd3ff"

style roadmap_scene_button is button:
    background Solid("#06131daa")
    hover_background Solid("#0e2d3fcc")
    selected_background Solid("#173c52dd")
    xfill True
    yminimum 50
    padding (14, 8, 14, 8)

style roadmap_scene_button_text is button_text:
    font "fonts/Barlow-Light.ttf"
    size 22
    color "#8caec0"
    hover_color "#dff2ff"
    selected_color "#5cd3ff"

style roadmap_legend_text:
    font "fonts/Barlow-Light.ttf"
    size 18
    color "#7f9dad"

# Rejouer le choix du J15 avec sa scène et ses messages, pas sur un écran vide.
label roadmap_prepare_j15_scene:
    $ current_day = day_id = 15
    $ current_period = "Après-midi"
    $ cafeteria_food_level = "medium"
    $ j15_restore_kael_history()
    $ corridor_current = "cafeteria"
    $ scripted_room_current = "couloir_cafeteria"
    scene couloir_cafeteria at adaptive_fullscreen
    play music audio.music_politics fadein .4
    $ showGroup([("noam","agace"), ("mara","agace"), ("iris","inquiet"), ("lysa","blase"), ("sael","mefiant"), ("nyra","raison"), ("ryn","colere"), ("tomas","raison")], instant=True)
    return

label roadmap_resume_j15_choice:
    call roadmap_prepare_j15_scene from _call_roadmap_j15_prepare_choice
    jump _15_0_1_1_0_CHOIX_VOTE

label roadmap_resume_j15_kael:
    call roadmap_prepare_j15_scene from _call_roadmap_j15_prepare_kael
    jump _15_0_1_1_0_ROUTE_KAEL

label roadmap_resume_j15_debate:
    $ j15_restore_kael_history()
    $ cafeteria_food_level = "medium"
    jump j15_vote_archive_begin

label roadmap_resume_j15_ballot:
    $ current_day = day_id = 15
    $ current_period = "Après-midi"
    $ cafeteria_food_level = "medium"
    $ j15_restore_kael_history()
    $ unlock_dossier_chapter(5)
    $ unlock_dossier_prop("p5_vote_archive")
    $ unlock_dossier_arg("p5_transparence")
    $ unlock_dossier_arg("p5_donnees_privees")
    $ unlock_dossier_arg("p5_validation")
    $ unlock_dossier_arg("p5_index_complet")
    jump j15_vote_archive_ballot

# Old saves lack the branch-specific flags. Ask for the missing major
# decisions instead of silently assigning the DLC an impossible "refuser".
default kd_roadmap_needs_meal_choice = False
default kd_roadmap_needs_policy_choice = False
default kd_roadmap_devoures_target = None

label roadmap_resume_devoures:
    if kd_roadmap_needs_meal_choice:
        menu:
            "Pour reprendre cette chronologie, quel choix retenir au jour 22 ?"
            "Dénoncer Elen devant les autres.":
                $ devoures_choice = "denoncer"
            "Protéger Elen pour l'instant.":
                $ devoures_choice = "proteger"
            "Accepter le repas en sachant ce qu'il contient.":
                $ devoures_choice = "manger"
    if kd_roadmap_needs_policy_choice:
        menu:
            "Quel choix retenir au jour 26 ?"
            "Distribution commune.":
                $ devoures_policy = "collectif"
            "Contrôle des accès par la garde.":
                $ devoures_policy = "autorite"
            "Entraide dans le dortoir.":
                $ devoures_policy = "rupture"
    $ kd_roadmap_needs_meal_choice = False
    $ kd_roadmap_needs_policy_choice = False
    jump expression kd_roadmap_devoures_target

label roadmap_resume_devoures_policy:
    scene bg_repos at adaptive_fullscreen
    $ showGroup([("mara","agace"),("nyra","raison"),("julian","determine"),("sael","fatigue"),("kael","raison"),("noam","reflexion"),("elen","triste")], instant=True)
    $ close_up("elen")
    jump expression "devoures_j26_policy"
