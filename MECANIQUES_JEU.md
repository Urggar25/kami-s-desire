# Catalogue des mécaniques et outils de développement

> **Lecture obligatoire avant toute modification du dépôt.** Ce document est la carte des outils déjà disponibles pour construire une nouvelle journée de jeu. Toute nouvelle mécanique, tout nouvel effet ou écran réutilisable doit être ajouté ici dans la même modification.

Dernier audit complet : **30 septembre 2026** — refonte de la mise en scène (tempo, caméra, cut-ins, procès) : **12 novembre 2026** — sources Ren'Py actives sous `game/`, hors traductions, sauvegardes `.bak` et écrans internes non destinés à être appelés directement.

## Mode d'emploi

- Les exemples sont des appels Ren'Py d'une ligne, prêts à adapter.
- `call screen` est réservé aux écrans qui renvoient une valeur avec `Return()` ; `show screen` sert aux overlays persistants.
- Les noms précédés de `$` sont des fonctions Python exposées au script Ren'Py.
- Les mini-jeux doivent être lancés par leur **label public**, pas par leurs sous-écrans internes.
- Après toute évolution d'une API ci-dessous, mettre à jour son entrée et la date d'audit.

## Minijeux développés

| Nom | Description en une ligne | Fichier source | Exemple d'appel en une ligne |
|---|---|---|---|
| Kit commun de mini-jeu | Fournit compte à rebours, tutoriel, aide, défis, retry, rang S–D et records persistants. | `game/minijeu/_kit.rpy` | `call mk_show_results("SYNCHRONISATION", score, 100, mg_id="synchro", retries=mk_get_retries("synchro"))` |
| Réfutation | Affirmations qui défilent avec failles cliquables (`[[...]]`), fragments d'arguments à sélectionner sur la tablette (molette, Q/E, gâchettes) et injection sur la faille ; 3 points de crédibilité, retour `("success"|"failure", fragment_id)`. DA du jeu : HUD cyan, failles ambre, erreurs en magenta Kami. Utilisé au J1 (radio de Lysa). | `game/minijeu/refutation.rpy`, `game/minijeu/refutation_assets/`, `game/noam_interupt.rpy` (données J1) | `call refutation_run("j1_radio")` |
| Déclarer une réfutation | Enregistre un duel : affirmations `(locuteur, expression, texte)`, fragments `(id, libellé)`, solution `{(affirmation, faille): fragment}`, répliques d'échec, crédibilité et durée par affirmation. | `game/minijeu/refutation.rpy` | `$ refutation_register("j8_kael", statements=[...], fragments=[...], solution={(2, 0): "photo"})` |
| VERSUS (débat face-à-face) | Écran coupé par une fracture néon (Noam à gauche, adversaire à droite, locuteur éclairé, l'autre assombri, réplique tapée sous lui). Deux timelines indépendantes : les propos (adversaire et Noam, contradictions `[[ ]]` en rouge) et les arguments (3 max, chacun avec son heure d'apparition, sa charge et sa durée, à cheval sur plusieurs propos). Bon argument lancé pendant le bon propos = impact, temps figé, riposte de Noam, fracture à droite ; mauvais argument/moment = rejet ; contradiction ignorée = recul. Retour `("success"\|"failure", impacts)`. Clic ou 1/2/3. | `game/minijeu/versus.rpy`, `game/minijeu/versus_assets/`, `tools/gen_versus_assets.py`, habillage `game/images/trial/` | `call versus_run("versus_demo")` |
| Déclarer un VERSUS | Enregistre un duel : `script` de propos `dict(who, text, expr, time, answer, reply, hit_expr)` et `arguments` `dict(id, label, at, life)` ; seuils `win_x`/`lose_x`, pas `step`/`ignore_step`, `charge`, `cps`, `pace` (multiplicateur global de durée des propos et des arguments). Après un impact, la fin du propos brisé est sautée pour garder les deux timelines calées. Banc d'essai : `jump versus_demo`. | `game/minijeu/versus.rpy` | `$ versus_register("j8_mara", opponent="mara", script=[dict(text=_("Personne n'est sorti [[après minuit]]."), answer="registre")], arguments=[dict(id="registre", label=_("Le registre"), at=0.3, life=6.0)])` |
| Entretiens individuels (J3) | Suspension de séance : un seul représentant à l'écran, flèches/pastilles pour naviguer, visage selon l'adhésion live (souriant = pour, neutre = hésite, stressé = contre, sans afficher le vote), un entretien par personne débouchant sur une Réfutation dont les fragments sont les arguments débloqués ; le fragment gagnant fait pencher vers le pour ou le contre (`J3P_EFFECTS`). Remplace l'ancien écran « Choix du thème ». | `game/minijeu/persuasion_j3.rpy`, `game/minijeu/persuasion_assets/` | `call j3_persuasion_run from _call_j3_persuasion_run` |
| Débat — phase 1 : ouverture (« Fatal Assembly ») | Recompose une phrase par glisser-déposer sous pression : plateau holographique du Conclave, chrono circulaire segmenté (cyan → ambre à 60 s → magenta à 30 s, battements de cœur et alarme des bords à 10 s), Kami qui surgit avec des bulles aux seuils de temps, après 3 et 6 erreurs, à la réinitialisation et à la réussite, bulles de réaction des représentants (erreurs, séries de bons placements, relances périodiques). Calcule ensuite score, Kamyz et rang. | `game/minigame_debat_phase1.rpy`, `game/minijeu/fatal_assembly_assets/` | `call debat_phase1_run(mg_id="fatal_assembly", title="FATAL ASSEMBLY")` |
| Pression Fatal Assembly | Répliques modifiables des représentants (`FA_REP_WRONG`, `FA_REP_GOOD`, `FA_REP_IDLE`) et de Kami (`FA_KAMI_LINES`, `DEBAT_PHASE1_PRESSURE_COMMENTS`) ; déclenchement manuel possible pendant le mini-jeu. | `game/minigame_debat_phase1.rpy` | `$ fa_fx_event("say_kami", None, "colere", _("Plus vite."))` |
| Débat — phase 2 : contradictions | Fait défiler des déclarations à buzzer et applique les influences du débat selon les objections. | `game/minigame_debat_phase2.rpy` | `$ debat_phase2_dialogues_active = MA_LISTE; call debat_phase2_minigame` |
| Haltères / rythme sportif | Demande de cliquer dans une zone mobile, avec répétitions, chrono, défis et événements sportifs. | `game/minigame_halteres.rpy` | `call minijeu_halteres_run(mg_id="halteres", target_reps=10, duration=60.0, base_speed=0.9)` |
| Tracé QTE générique | QTE réutilisable en trois temps : attendre, maintenir puis suivre un tracé sans trop s'en écarter. | `game/minijeu/trace_qte.rpy` | `call trace_qte_run(mg_id="trace_reveil", path_type="curve_right", time_limit=6.0, tolerance=55)` |
| Séquence cinématique de tracés | Enchaîne plusieurs tracés sans retry, conserve chaque réussite ou échec et zoome cumulativement le fond après chaque succès. | `game/minijeu/trace_qte.rpy` | `call trace_qte_sequence([{"path_type": "arc", "time_limit": 1.2}], "bg_cg052", zoom_step=0.065)` |
| Brouillon d'amendement | Assemble des fragments manuscrits, efface les mots gênants et matérialise l'autosabotage de Noam. | `game/minijeu/amendement_brouillon.rpy` | `call amendement_brouillon_play` |
| Fracture QTE | Enchaîne six touches sous chrono avec trois vies et retourne un booléen de réussite. | `game/minijeu/fracture_qte.rpy` | `call j601_play_fracture` |
| Signal instable | Maintient un curseur dans une zone verte tout en validant des éclats QTE pendant 38 secondes. | `game/minijeu/signal_instable.rpy` | `call j601_play_signal_instable` |
| Signal vivant | Assigne neuf fréquences à quatre slots, équilibre trois jauges, pulse quatre quadrants et détruit des orbes. | `game/minijeu/signal_vivant.rpy` | `call j901_play_signal_vivant` |
| Stabilisation | QTE narratif de stabilisation avec séquences de touches, pression temporelle et résultat booléen. | `game/minijeu/stabilisation.rpy` | `call j801_play_stabilisation` |
| Objection fracturée | Duel verbal où les mots gris passent, les rouges s'esquivent et les bleus se renvoient au clic. | `game/minijeu/objection_fracturee.rpy` | `$ j4_objection_result = renpy.call_screen("day4_objection_fracturee")` |
| Contradiction face à Julian | Repère trois fragments contestables dans huit déclarations et choisit la bonne réplique avant la fin du temps. | `game/minijeu/day3_julian_crossfire.rpy` | `call day3_julian_clash_minigame` |
| Fouille frénétique du bureau | Sélectionne des objets puis suit leur tracé en maintenant le clic sans s'en écarter. | `game/minijeu/fouille_bureau.rpy` | `call fouille_bureau_run` |
| Enquête du jour 7 | Explore cinq pistes parmi dix via lieux point-and-click, fiches d'indices et dossier final. | `game/minijeu/enquete_jour7.rpy` | `call j701_investigation` |
| Tri des livraisons | Trie des colis sur tapis roulant par glisser-déposer avec gravité et cadence adaptative. | `game/minijeu/rangement/rangement.rpy` | `call rangement_play` |
| Hack labyrinthe | Moteur de grille avec sentinelles, dash, pièges, boosts, sens uniques, pare-feu et balises. | `game/minijeu/hack/hack_labyrinthe.rpy` | `call j901_play_hack` |
| Hack labyrinthe bonus | Variante bonus du même moteur avec son propre circuit et sa boucle de retry. | `game/minijeu/hack/hack_labyrinthe.rpy` | `call j710_play_hack_bonus` |
| Les 7 jours oubliés | Relie des indices sur une carte mentale afin de reconstruire une chronologie. | `game/minijeu/7jours_oublies.rpy` | `call _11_0_1_2_MINIJEU_7JOURS` |
| Consultation des caméras | Croise heures et salles dans des archives vidéo et déclenche une révélation spéciale sur la bonne combinaison. | `game/minijeu/consultation_cameras.rpy` | `call _11_0_1_3_MINIJEU_CAMERAS` |
| Procès PARADOX — ouverture | Initialise le combat de boss du J12 : balance liberté/sécurité, intégrité du noyau PARADOX et indices d'enquête débloqués. | `game/minijeu/paradox_j12.rpy`, `game/minijeu/paradox_assets/` | `call j12_paradox_begin` |
| Procès PARADOX — phase 1 « Collision » | Cartes d'arguments liberté (cyan) / sécurité (ambre) en mouvement : clic gauche défendre, clic droit rejeter, précision sur cadre d'approche (PARFAIT/BIEN/JUSTE), combos, pensées parasites ; ≥ 55 % de précision débloque l'indice 3. | `game/minijeu/paradox_j12.rpy` | `call j12_paradox_phase1` |
| Procès PARADOX — phase 2 « Battlefield » | Bataille navale 8×8 asymétrique (PARADOX vise parfois via les caméras) avec cinq avantages limités (caméras 3×3, flotte mobile, tirs horizontal/vertical, interception), chacun +1 sécurité ; victoire = indice 5, caméras = indice 4, défaite = un cœur de moins en phase 3. | `game/minijeu/paradox_j12.rpy` | `call j12_paradox_phase2` |
| Procès PARADOX — phase 3 « The Silent Murder » | Enquête type Murdoku 6×6 à salles irrégulières : glisser-déposer des représentants (un par ligne/colonne/salle), mobilier inspectable, indices de surveillance scellés (+1 sécurité à l'ouverture), 3 cœurs, validation, accusation, preuve, reconstitution animée ; solution unique sans indice bonus. | `game/minijeu/paradox_j12.rpy` | `call j12_paradox_phase3` |
| Procès PARADOX — verdict | Anime la balance finale et remplit `j12011_wire_result` (`"security"` en cas d'égalité) et `j12011_vote_data`. | `game/minijeu/paradox_j12.rpy` | `call j12_paradox_verdict` |
| Sept différences — Juliette | Compare deux dessins, mémorise quatre différences et joue une réaction narrative pour chacune. | `game/minijeu/sept_differences_j13.rpy` | `call j13_sept_differences_run` |
| Veste de Mara — jour 25 | Examine trois zones de la veste au survol, tremble puis zoome progressivement sous la lampe et poursuit automatiquement deux secondes après la dernière observation. | `game/minijeu/j25_enquete_photo_porte.rpy` | `call j25_examiner_veste` |
| Photographie — jour 25 | Cadre une CG zoomée aux bords, capture avec Espace ou Entrée et affiche le cadrage figé en photo pendant une seconde après le flash. | `game/minijeu/j25_enquete_photo_porte.rpy` | `call j25_prendre_photo` |
| Signal à la porte d'Iris | Reconnaît trois frappes rapides puis deux lentes sur une partition lumineuse, avec repère de tempo et nouvelles tentatives. | `game/minijeu/j25_enquete_photo_porte.rpy` | `call j25_toquer_iris` |
| Préparer le plateau | Mini-jeu court de sélection d'objets sous chrono pour la préparation du jour 7. | `game/scenario/7_0_1.rpy` | `call j701_play_plate` |
| Garder son calme | Choix chronométrés successifs qui mesurent la maîtrise de Noam. | `game/scenario/7_0_1.rpy` | `call j701_play_calm` |
| Console instable | Calibre des valeurs d'une console avant verrouillage et révélation. | `game/scenario/7_0_1.rpy` | `call j701_play_console` |
| Nettoyer / chercher le dessin | Balaye des particules et anomalies pour retrouver un élément caché. | `game/scenario/7_0_1.rpy` | `call j701_play_search_drawing` |


| Cut-in interruption — Noam | Fond en fondu, entrée du corps à 0,50 s avec overshoot/mini-tremblement à 0,70 s, clignement unique facultatif, sortie en fondu à 1,74 s et retour automatique à 2 s. Sons `audio/sfx_interrupt_intro.wav` (0 s), `audio/sfx_interrupt_impact.wav` (0,70 s), `audio/sfx_interrupt_outro.wav` (1,70 s). Calques corps/yeux alignés sur le même canevas. Prévisualisation au début du J2. | `game/noam_interupt.rpy` | `call play_noam_interupt` (ou `call play_noam_interupt(blink=False)`) |

## Mécaniques de jeu

| Nom | Description en une ligne | Fichier source | Exemple d'appel en une ligne |
|---|---|---|---|
| Temps libre social | Annonce la phase par un carton animé, ouvre la carte sociale, propose les scènes disponibles et fait progresser les liens persistants. | `game/scenario/free_time.rpy` | `call START_FREE_TIME(next_label="_JOUR_SUIVANT")` |
| Enquête à PA en exploration libre (J26, route Tomas) | Parcours exclusivement par les couloirs existants, sprites et hotspots directement cliquables dans les salles (aucune carte/menu de choix des salles), 5 PA/jour, confirmation puis collecte d’arguments ; les photos de preuves obligatoires restent gratuites. | `game/investigation_pa.rpy`, `game/scenario/map.rpy`, `game/dlc/doppelganger_routes/scenario/26_0_1_1_0_1.rpy` | `$ investigation_pa_begin(26, 5); call CORRIDOR_NAVIGATION(corridor_current)` |
| Exploration libre scénarisée | Autorise la visite d'un nombre limité de salles sans personnages ni activités de temps libre. | `game/scenario/free_time.rpy` | `call START_EXPLORATION_LIBRE(next_label="_RETOUR", required_visits=2, allowed_rooms=["archive", "maintenance"], title="Inspection")` |
| Découvertes quotidiennes d'exploration | Lance une traversée libre vers une destination narrative obligatoire, avec détours et observations possibles dans les salles accessibles sur le chemin. | `game/daily_exploration.rpy`, `game/scenario/free_time.rpy`, `game/scenario/map.rpy` | `call OFFER_DAILY_EXPLORATION("_SUITE", 0, ["archive", "cafeteria", "conclave"], "Rejoindre le vote", "conclave")` |
| Interaction de lien | Sélectionne et joue la prochaine scène de lien disponible pour un personnage. | `game/scenario/free_time.rpy` | `call FREE_TIME_CHARACTER_INTERACT("lysa")` |
| Relecture d'un souvenir de lien | Rejoue une mémoire débloquée sans consommer un créneau ni modifier la progression. | `game/scenario/free_time.rpy` | `call REPLAY_CHARACTER_LINK("lysa", 1)` |
| Navigation par couloirs | Fait circuler le joueur entre couloirs, portes et salles du Conclave. | `game/scenario/map.rpy` | `call CORRIDOR_NAVIGATION(start_corridor="dortoir")` |
| Carte du Conclave | Ouvre la carte de déplacement manuel et filtre les salles accessibles. | `game/scenario/map.rpy` | `call OPEN_CONCLAVE_MAP` |
| Salles panoramiques à hotspots | Compose les variantes d'une pièce, expose leurs zones cliquables et peut neutraliser les faux calques d'animation comme celui de `chambre3`. Dans `cafeteria3`, affiche de 0 à 6 calques `nourriture1` à `nourriture6` selon `cafeteria_food_level` (`high` = 6, `medium` = 3, `low` = 1, `empty` = 0, ou entier de 0 à 6). | `game/visuals/scene_backgrounds.rpy` | `use room_scene_background("cafeteria"); use room_scene_interactions("cafeteria")` |
| Plan fixe pour diffusions et CG | Désactive le zoom et l'autofocus des dialogues pour `bg_diffusion_*` et `bg_cg*` ; les autres scènes gardent la caméra automatique. | `game/script.rpy` | `scene bg_diffusion_champagne at adaptive_fullscreen` |
| Éclairage automatique des décors | Teinte dynamiquement les scènes et les fonds d'ouverture de porte selon `current_period` sans dupliquer les images. | `game/visuals/scene_backgrounds.rpy`, `game/scenario/map.rpy` | `scene bg_cafeteria at adaptive_fullscreen` |
| Affichage individuel de personnage | Affiche, remplace ou repositionne un sprite en mémorisant expression et position. | `game/script.rpy` | `$ showP("lysa", "blase", 0.72)` |
| Affichage de groupe | Place les personnages avec entrées/sorties animées ; les positions hors écran des compositions historiques sont remappées sans changer leur ordre, et les sprites gardent leur échelle nominale même dans les grands groupes. | `game/transform.rpy` | `$ showGroup([("noam", "neutre", 0.25), ("lysa", "blase", 0.75)])` |
| Caméra cinématique | Déplace et zoome les couches décor/personnages avec trajectoires indépendantes et bornées. Un reset immédiat retire les transforms de couche. Le zoom automatique est limité à 1,67, y compris dans les grands groupes ; les gros plans explicites restent disponibles. | `game/script.rpy` | `$ cam_move(fx=0.68, fy=0.45, z=1.25, t=0.4)` |
| Autofocus du locuteur | Recadre directement sur le sprite qui parle à chaque réplique, même après restauration ou déplacement du même locuteur ; le suivi souris part aussi de la cible finale. Respecte les plans manuels et atténue les autres sans transparence. | `game/script.rpy` | `lysa blase "On n'a pas le temps."` |
| Noms inconnus puis révélés | Affiche un alias tant qu'un nom n'est pas connu et persiste son déblocage. | `game/script.rpy` | `$ unlock_character_name("anya")` |
| Expressions et tenues composées | Génère les sprites animés depuis corps, tenue, bras, bouche, yeux et accessoires équipés. | `game/visuals/images.rpy` | `$ showP("noam", "reflexion", 0.50)` |
| Tenue pompom girl d'Iris | Ajoute une tenue de cheerleader complète avec cinq poses de bras détourées sur les textures historiques d'Iris. | `game/images/character/iris/tenue3.png`, `game/images/character/iris/bras_long_corps_tenue3.png`, `game/visuals/images.rpy` | `$ unlock_profile_skin("iris", "tenue3")` |
| Personnages inconnus génériques | Produit des portraits homme/femme inconnus avec expressions composées. | `game/systems/unknown_characters.rpy` | `show expression unknown_expression("female", "neutre") as inconnue` |
| Choix critique | Présente 2 à 4 décisions majeures dans un HUD adaptatif avec Noam glitché. | `game/ui/critical_choice.rpy` | `menu (screen="critical_choice", noam_expr="hesitation"):` |
| Statistiques persistantes | Gère les niveaux et l'XP persistants entre parties, le délai anti-farm de 60 secondes, le surplus d'XP, l'affichage de progression dans la tablette et une cérémonie cinématique plein écran à chaque niveau (anneaux/icônes de tablette agrandis, charge, flash, onde de choc, ancien et nouveau palier, file d'animations). | `game/systems/stats_system.rpy` | `$ award_stat_xp("logique", 2)` |
| Dialogue conditionné par les stats | Jours 1 à 30 (sur les branches implémentées) : menus de trois réponses ordinaires attribuant chacune 1 XP, complétées selon l'enjeu par zéro, une ou exceptionnellement deux réponses conditionnelles sans XP, chacune accompagnée d'une courte scène supplémentaire propre au personnage et à l'enjeu, progression persistante et rééquilibrage contextuel des six statistiques. | `game/stat_dialogues.rpy`, `game/stat_dialogues_11_20.rpy`, `game/stat_dialogues_21_30.rpy` | `call play_stat_dialogue("d3")` |
| Arguments globaux | Débloque un argument de débat de manière persistante et compatible avec les anciennes sauvegardes. | `game/script.rpy` | `$ add_argument("Le coût humain")` |
| Notification d'argument | Affiche un panneau animé signalant au joueur qu'un argument vient d'être obtenu. | `game/screens.rpy` | `show screen argument_unlock("Le coût humain")` |
| Dossier de vote | Organise propositions et arguments par chapitre avec progression, jauge et déblocages. | `game/systems/votes/vote_dossier.rpy` | `$ unlock_dossier_arg("id_argument"); show screen vote_dossier` |
| Préparation du scrutin (J2) | Consultation facultative des arguments et classement manuel des onze autres représentants selon les hypothèses du joueur ; distingue les arguments retrouvés pendant la partie des déblocages persistants, sans modifier les votes. | `game/scenario/2_canon.rpy` | `call screen day2_current_vote_codex` |
| Prise de photographie d’indice | Capture une vraie image PNG du rendu Ren’Py (960 × 540), joue un obturateur et une vignette pendant une seconde puis conserve exactement les octets photographiés dans la sauvegarde et la fiche du dossier ; utilise l’illustration du lieu en secours. | `game/investigation_pa.rpy`, `game/investigation_system.rpy` | `call investigation_evidence_photo_take("j26_photo_flacon")` |
| Frise chronologique des preuves | Présente les faits débloqués sur une table d'enquête filtrable, avec fiches papier illustrées, navigation chronologique, détail des connexions et compatibilité des anciennes sauvegardes. | `game/investigation_system.rpy`, `game/images/hud/investigation/evidence/`, `game/images/hud/investigation/ui/`, `game/images/hud/investigation/dossier_quick_access.png` | `$ investigation_add("photo_lea_disparue"); call investigation_open_dossier` |
| Analyse vidéo d'enquête | Fournit timeline, lecture, ralenti, image par image et zones inspectables pour les archives de surveillance. | `game/investigation_system.rpy` | `call investigation_video_run("kael_photo", "bg_chambre", False)` |
| Inspection visuelle d'indice | Permet de zoomer et d'inspecter des zones d'une image jusqu'à identifier un détail narratif requis. | `game/investigation_system.rpy` | `call investigation_image_run("juliette_copy")` |
| Exploration des conduits | Propose des embranchements courts, cartographie la route et garantit une convergence sans softlock. | `game/investigation_system.rpy` | `call investigation_conduit_run("survey")` |
| Inspection de salle | Déclenche zoom, secousse et bulle BD au survol de cinq zones invisibles, puis relie la salle inspectée à un indice du dossier. | `game/investigation_system.rpy` | `call investigation_room_run` |
| Objection Protocol | Confronte une déclaration à un indice du dossier et renvoie `(indice, résultat)` pour distinguer contradiction correcte, preuve insuffisante, erreur ou impossibilité. | `game/investigation_system.rpy` | `call objection_protocol_run("Je n'étais pas là.", "mara_exploration", ("conduits_chambres",)); $ objection_result = _return` |
| Vote final animé | Recueille Pour/Abstention/Contre sous chrono puis dépouille les bulletins avec résultat d'amendement. | `game/vote_phase3_final.rpy` | `call vote_phase3_final` |
| Dépouillement animé (scrutin secret) | Habillage VERSUS : écran coupé par la fracture, jauges POUR (cyan) / CONTRE (rouge) et boîte ABSTENTION (ambre) ; chaque bulletin numéroté sort de l'urne, se retourne puis file en éclat vers sa jauge, sans jamais afficher de nom ; premier CONTRE = VETO tamponné et amendement barré ; verdict ADOPTÉ/REJETÉ. Clic : accélère puis passe le verdict. Les appelants préparent `vote_phase3_results` / `vote_phase3_pending_votes` comme avant. | `game/systems/votes/vote_tally.rpy`, `game/systems/votes/tally_assets/`, `tools/gen_tally_assets.py`, `game/vote_phase3_final.rpy` (`vote_phase3_tally_step`) | `$ renpy.call_screen("vote_phase3_tally_screen")` |
| Codex persistant | Débloque des entrées, les regroupe en packs et lie automatiquement les termes des dialogues. | `game/codex.rpy` | `$ unlock_codex_page("id_entree")` |
| Affinité et profils | Modifie l'affinité, débloque les sections de profil et enregistre les alignements de débat. | `game/systems/systems_profiles_codex.rpy` | `$ add_affinity("lysa", 1)` |
| Garde-robe et accessoires | Débloque, équipe et prévisualise tenues et accessoires persistants des personnages. | `game/systems/systems_profiles_codex.rpy` | `$ unlock_profile_skin("lysa", "tenue_02")` |
| Codes promotionnels | Valide un code, marque son usage persistant et accorde son contenu. | `game/systems/systems_profiles_codex.rpy` | `$ promo_result = apply_promo_code("KAMI2026")` |
| Succès | Débloque un succès persistant et affiche automatiquement sa notification. | `game/systems/succes.rpy` | `$ unlock_succes("id_succes")` |
| Éclats de désir | Ajoute une monnaie persistante avec notification et protection contre les doubles récompenses. | `game/systems/kami_shop_events.rpy` | `$ kami_grant_desire_reward("jour_10_fin", 25)` |
| Boutique de Kami | Achète et prévisualise des cosmétiques avec les éclats de désir. | `game/systems/kami_shop_events.rpy` | `textbutton "Boutique" action ShowMenu("kami_shop_menu")` |
| Galerie CG/vidéos | Détecte les CG `bg_cg…` et les anciens identifiants `cg…`, regroupe leurs variantes, gère leur déblocage et les présente dans la galerie. | `game/ui/menu.rpy` | `$ unlock_gallery_image("bg_cg053")` |
| Roadmap interactive | Débloque, complète et affiche les nœuds de progression avec téléportation de développement. | `game/roadmap/roadmap_menu.rpy` | `$ roadmap_unlock("jour_10"); call screen roadmap_menu` |
| Carte narrative | Visualise les branches déjà vues à partir des labels atteints dans les différentes routes. | `game/roadmap/story_map.rpy` | `call screen story_map_menu` |
| Évènement « Sept Questions » | Gère calendrier, étapes quotidiennes, quiz, scores et récompenses persistantes. | `game/events/seven_questions/event_data.rpy`, `game/events/seven_questions/event_screens.rpy` | `textbutton "Sept Questions" action ShowMenu("seven_questions_event_menu")` |
| Curseur virtuel manette | Convertit stick, boutons et gâchettes en déplacement, clics et molette de souris pour les PnC/drag-and-drop. | `game/ui/gamepad_cursor.rpy` | `show screen gamepad_virtual_cursor` |

## Mécaniques visuelles

| Nom | Description en une ligne | Fichier source | Exemple d'appel en une ligne |
|---|---|---|---|
| Impacts cinématiques directionnels | Combine flash bref, micro-gel, recul amorti gauche/droite et accentuation RVB selon quatre intensités ; utilisable dans les combats et QTE narratifs. | `game/impact_fx.rpy` | `call impact_fx("critical", direction="left")` |
| Éclaboussures de sang | Superpose des textures transparentes temporaires sur l'écran lors d'une blessure confirmée : petites gouttes (`screen`) ou projection latérale (`spray`). | `game/impact_fx.rpy`, `game/images/effects/impact_blood_screen.svg`, `game/images/effects/impact_blood_spray.svg` | `call impact_fx("brutal", direction="right", blood="screen")` |
| Flashs d'impact | Transitions blanche, rouge ou cyan prêtes pour révélation, coup et signal système. | `game/motion_design/scene_visuals.rpy` | `with flash_red` |
| Coupure et fondus | Fournit coupure noire, dissolution rapide et dissolution douce. Les transitions standard `dissolve` (0,2 s) et `fade` (0,4 s) sont raccourcies globalement dans `kd_staging.rpy`. | `game/motion_design/scene_visuals.rpy`, `game/kd_staging.rpy` | `with cut_black` |
| Secousse paramétrable | Secoue décor et personnages avec intensité et durée configurables. | `game/motion_design/scene_visuals.rpy` | `$ shake(18, 0.5)` |
| Impact combiné | Combine flash coloré et secousse en un seul appel. | `game/motion_design/scene_visuals.rpy` | `$ impact(intensity=14, duration=0.35, color="#ffffff")` |
| Bandes cinéma | Anime un letterbox en haut et en bas pour cadrer une séquence dramatique. | `game/motion_design/scene_visuals.rpy` | `$ letterbox_on(h=110, t=0.4)` |
| Interjection plein écran | Projette un texte façon objection/verdict, avec slam, fond graphique et secousse optionnelle. | `game/motion_design/scene_visuals.rpy` | `$ interject("OBJECTION !", color="#5cd3ff")` |
| Vignette de stress périphérique | Fait respirer une ombre diffuse dans les seuls bords et coins, sans masquer le centre ni encadrer l'image en rouge. | `game/motion_design/scene_visuals.rpy`, `game/images/effects/stress_vignette.svg` | `$ danger_on()` |
| Révélation d'un double | Coupe presque tout son et toute lumière, révèle des yeux puis un sourire dans le noir et peut conclure par un screamer sec. | `game/motion_design/scene_visuals.rpy`, `game/images/effects/doppelganger_eyes.svg`, `game/images/effects/doppelganger_smile.svg` | `$ doppelganger_reveal(screamer=True)` |
| Image sous lampe | Plonge presque entièrement décor et personnages dans le noir, puis révèle une zone nette avec un faisceau mobile suivant cinq parcours aléatoires fermés. | `game/motion_design/scene_visuals.rpy`, `game/images/effects/flashlight_vignette.svg`, `game/script.rpy` | `$ flashlight_on(); pause; $ flashlight_off()` |
| Transitions d'horreur | Regroupe fondu rampant, noir instantané/lent, pulsation rouge, glitch, saut de signal, déchirure mnésique, suffocation et pixellisation. | `game/motion_design/scene_visuals.rpy` | `with signal_stutter` |
| Transforms d'angoisse | Applique zoom lent, dérive, flash dur, respiration sombre, rémanence, poussée, progression dans un conduit ou inclinaison. | `game/motion_design/scene_visuals.rpy` | `show bg_conduit_reseau at corridor_crawl` |
| Décors animés | Anime visiblement les fonds calmes, oppressants ou embarqués par dérive, avancée lente ou flottement de navette. | `game/motion_design/scene_visuals.rpy` | `scene bg_observation at adaptive_fullscreen, living_background` |
| Clignement des yeux | Ferme et rouvre des paupières animées sans bloquer durablement la scène. | `game/transform.rpy` | `$ blink()` |
| Transition contextuelle de jour | Rejoue le carton historique plein écran lorsque Noam s'endort, ou anime seulement le compteur HUD lorsqu'il reste éveillé. | `game/transform.rpy`, `game/ui/day1_interface.rpy` | `call end_day("18", sleeping=True)` |
| Transition localisée de période | Détecte automatiquement toute modification de `current_period` et anime uniquement le badge HUD en haut à droite. | `game/ui/day1_interface.rpy` | `$ current_period = "Après-midi"` |
| Carte de chapitre | Affiche pendant cinq secondes le statut et le titre d'un chapitre sur fond noir. | `game/transform.rpy` | `call show_chapter_title("CHAPITRE II", "Les fractures")` |
| Carton de titre libre | Anime l'apparition, la tenue et la disparition d'un titre localisé centré avec alerte Kami. | `game/transform.rpy` | `call show_custom_title("Temps libre")` |
| HUD jour, période et accès rapides | Affiche un panneau sci-fi compact avec progression du cycle et trois boutons iconographiques vers la tablette, le dossier d'enquête et le menu système. | `game/ui/day1_interface.rpy` | `$ current_period = "Soir"; show screen day_period_hud` |
| Réveil trouble | Superpose respiration, scan et mise au point selon un niveau d'éveil. | `game/ui/day1_interface.rpy` | `show screen day1_wakeup_overlay(level="heavy")` |
| Overlay de souvenir | Ajoute teinte violette, vignette et grain filmique autour d'un flashback. | `game/day0_ui.rpy` | `show screen day0_flashback_overlay with d0_flashback_entry` |
| Diffusion portrait de Kami | Cadre un interlocuteur devant un fond expressif de Kami avec portrait dynamique et chrome broadcast. | `game/transform.rpy` | `scene bg_diffusion_taquin; show screen kami_broadcast_ui; $ bc_show("ryn", "colere"); ryn "Non."; $ bc_hide()` |
| Décors narratifs et CG des jours 8 à 21 | Fournit les fonds du réseau, de la cavité, de la salle Goumi et de la navette, ainsi que les CG de révélations `bg_cg040` à `bg_cg059`, dont les confrontations de doubles et les fins alternatives des jours 20 et 21. | `game/visuals/scene_backgrounds.rpy`, `game/images/background/scene/`, `game/images/background/cg/` | `$ unlock_gallery_image("bg_cg058"); scene bg_cg058 at adaptive_fullscreen` |
| CG clés des jours 22 à 30 et fins tardives | Illustre les pivots narratifs `bg_cg060` à `bg_cg066` et réserve `bg_cg067` à `bg_cg070` aux fins « À ma place », « Le départ des autres », « Destination inconnue » et « Ceux qu'il veut libérer ». | `game/images/background/cg/`, `game/scenario/` | `$ unlock_gallery_image("bg_cg068"); scene bg_cg068 at adaptive_fullscreen` |
| Montage chibi | Joue une planche chibi comme une séquence rythmée avec cuts, impacts, particules et SFX synchronisés. | `game/trailer/chibi_montage.rpy` | `$ chibi_montage_play(CHIBI_MONTAGE_J701_NOAM)` |
| Boîte à outils bande-annonce | Fournit zooms, pans, grades, glitch RGB, titres, citations, letterbox et cartes de fin cinématiques. | `game/trailer/version_2_1_trailer_kit.rpy` | `show screen trl_title("LE CONCLAVE", kicker="ILS VOUS REGARDENT", slam=True)` |

## Mise en scène « procès » (Danganronpa / The Hundred Line)

Grammaire à utiliser en priorité pour rendre une scène dynamique. Règles d'usage : voir `AGENTS.md`, section « Mise en scène dynamique ».

| Nom | Description en une ligne | Fichier source | Exemple d'appel en une ligne |
|---|---|---|---|
| Cut-in d'accusation | Bande diagonale à la couleur du personnage, gros plan du visage avec l'expression courante, nom et réplique optionnelle en très gros, flash et impact sonore (≈1 s). | `game/kd_staging.rpy` | `call cutin("mara", _("C'EST FAUX !"))` |
| Panneaux de réactions | Affiche 2 à 4 visages en panneaux inclinés pour montrer des réactions simultanées à une révélation. | `game/kd_staging.rpy` | `call reactions([("elen", "peur"), ("ryn", "colere"), ("tomas", "peur")])` |
| Ouverture de séance du Conclave | Carton signature de 2,5 s (bandes défilantes du casting, titre claqué, sous-titre) à jouer au début de chaque débat/vote ; active le plateau de débat (`stage=False` pour l'éviter). | `game/kd_staging.rpy` | `call trial_intro(subtitle=_("JOUR [current_day]"))` |
| Gros plan | Coupe sèche sur le visage d'un personnage, les autres assombris ; relâché automatiquement quand un autre personnage parle. Sur le plateau de débat : plan `close` à la prochaine réplique du personnage. | `game/kd_staging.rpy` | `$ close_up("noam")` |
| Relâcher la caméra | Rend la main à l'autofocus après un plan manuel. | `game/kd_staging.rpy` | `$ release_cam()` |
| Plan d'ensemble | Revient immédiatement au plan large, tous les personnages en pleine lumière. | `game/kd_staging.rpy` | `$ wide_shot()` |
| Coup de zoom | Petit zoom brusque sur le plan courant pour ponctuer une réplique. | `game/kd_staging.rpy` | `$ punch_in(0.16)` |
| Plan incliné | Incline la caméra (malaise, manipulation) jusqu'au prochain recadrage. | `game/kd_staging.rpy` | `$ dutch(-6); $ dutch_off()` |
| Mot-clé coloré | Balise de texte qui met un indice ou un terme clé en gras et en couleur. | `game/kd_staging.rpy` | `mara "J'étais dans {k}ma chambre{/k}."` |
| Réplique criée | Balise de texte qui grossit, colore et met en gras un cri. | `game/kd_staging.rpy` | `ryn colere "{shout}TU TE FOUS DE MOI ?!{/shout}"` |
| Couleurs signature | Couleur unique par personnage (nom, cut-in, panneaux) et couleurs d'accent `KD_KEYWORD_COLOR`, `KD_DANGER_COLOR`, `KD_TRIAL_ACCENT`. | `game/kd_staging.rpy` | `$ c = kd_char_color("lysa")` |
| Visage cadré | Construit un gros plan carré du visage d'un personnage avec l'expression voulue (cadrage `KD_FACE_BOX`). | `game/kd_staging.rpy` | `add kd_face("iris", "peur", 340)` |
| Personnages inactifs assombris | Les personnages qui ne parlent pas sont assombris et désaturés (jamais transparents) ; le locuteur fait un petit sursaut à sa première réplique. | `game/script.rpy` | `$ restyle_char("lysa", "dim")` |
| Caméra libre à la souris | Option des préférences (désactivée par défaut) qui laisse le joueur explorer le plan avec la souris. | `game/script.rpy`, `game/screens.rpy` | `$ persistent.cinema_mouse_follow = True` |
| Alias d'expressions | Expressions utilisées par les scénarios sans calque dédié, redirigées vers l'expression la plus proche. | `game/visuals/images.rpy` | `julian vide "..."` |

### Plateau de débat du Conclave (`kd_trial_stage`)

Activé automatiquement par `call trial_intro(...)` tant que `bg_conclave` est affiché ; suspendu pendant les diffusions de Kami, CG et autres décors ; arrêté par `trial_end()`, au changement de jour ou à l'entrée dans un label `temps_libre*`. Remplace le mur de sprites par une salle circulaire filmée réplique par réplique (calque `kdtrial` entre `master` et l'interface). Option : `persistent.kd_trial_stage` (désactiver = mise en scène classique).

| Nom | Description en une ligne | Fichier source | Exemple d'appel en une ligne |
|---|---|---|---|
| Ouvrir le plateau | Active le plateau, plan d'ensemble d'ouverture, cadre néon et emblème ; `cast` limite les voisins visibles (sinon : locuteurs déjà entendus + groupe affiché + Noam). | `game/motion_design/kd_trial_stage.rpy` | `$ trial_begin(cast=["noam", "lysa", "mara", "ryn"])` |
| Reprise de séance multi-routes | Active ou restaure le plateau avec un casting explicite, sans changer le décor ; les groupes historiques restent disponibles si l'option est désactivée. Les minijeux et bulletins gardent leur interface dédiée. | `game/motion_design/kd_trial_stage.rpy` | `$ trial_session_resume(KDTS_RING[:12])` |
| Tension graphique du débat | Quatre niveaux (0 discussion cyan, 1 désaccord, 2 confrontation cyan/magenta, 3 rupture rouge/magenta) appliqués au prochain plan ; Kami possède une palette temporaire indépendante. Si aucun niveau n'est imposé, la tension suit la ponctuation. Les PNG, formes, animations et types de plans d'origine sont conservés. | `game/motion_design/kd_trial_stage.rpy` | `$ trial_tension(2)` |
| Fermer le plateau | Vide les calques `kdtrial` et `kdtrialhud` et rend la main à l'autofocus classique ; appel sûr avant initialisation. Les anciens objets de mobilier de la refonte annulée sont retirés au chargement et avant chaque nouveau plan. | `game/motion_design/kd_trial_stage.rpy` | `$ trial_end()` |
| Plan silencieux du plateau | Cadre immédiatement un représentant ou la salle, sans déclencher de réplique ; accepte une expression. | `game/motion_design/kd_trial_stage.rpy` | `$ trial_view("close", "iris", "inquiet")` |
| Départ d'un représentant | Retire le siège du casting présent et de la liste des voisins sans changer l'ordre spatial. | `game/motion_design/kd_trial_stage.rpy` | `$ trial_leave("ryn")` |
| Caméra orbitale automatique | Chaque locuteur a un siège sur l'anneau ; un changement de locuteur fait pivoter la caméra dans le sens le plus court (whip pan, traînées, flou de vitesse, parallaxe décor/typo/perso/pupitre), puis travelling lent pendant la réplique. | `game/motion_design/kd_trial_stage.rpy` | `ryn colere "Tu mens."` |
| Forcer un plan | Impose le plan de la prochaine réplique (de `tag` si précisé) : `medium`, `medium_l`, `medium_r`, `close`, `low`, `dutch`, `impact`, `trio`, `room`. | `game/motion_design/kd_trial_stage.rpy` | `$ trial_shot("low", "kael")` |
| Impact de cri | Gros plan, burst radial, aberration chromatique, flash et secousse ; automatique sur `{shout}` et les répliques criées avec huit répliques entre impacts automatiques. Plans forcés prioritaires. | `game/motion_design/kd_trial_stage.rpy` | `$ trial_impact("mara")` |
| Kami sur l'écran géant | Les répliques de Kami pendant le débat basculent sur l'écran du Conclave (tilt vertical, halo, scanlines, bouche animée) avec la pose choisie et palette magenta temporaire ; retour à la tension narrative au prochain plan humain. | `game/motion_design/kd_trial_stage.rpy` | `$ trial_kami("colere")` |
| Carte du locuteur | Carte inclinée à gauche (visage, initiale géante à la couleur signature, nom), réduite de 16 % et indépendante du roulis caméra ; entrée à chaque changement de locuteur, expression actualisée sur place. | `game/motion_design/kd_trial_stage.rpy` | `$ trial_shot("medium", "iris")` |
| Bande de dialogue du procès | Variante du `screen say` pendant le débat : bande sombre à liseré magenta, nom masqué quand la carte l'affiche. | `game/screens.rpy`, `game/motion_design/kd_trial_stage.rpy` | `$ kd_trial_say_active()` |
| Banc d'essai du plateau | Passe en revue tous les plans (console développeur). | `game/motion_design/kd_trial_stage.rpy` | `jump kd_trial_demo` |
| Assets du plateau | Décors étalonnés/floutés, cadre néon, typographie, pupitre, carte, traînées, burst ; régénérables par script (cairocffi, opencv, numpy, pillow). | `game/images/trial/`, `tools/gen_trial_assets.py` | `python tools/gen_trial_assets.py game/images/trial game/fonts/Rajdhani-SemiBold.ttf game/images/background/scene` |

## Mécaniques sonores

| Nom | Description en une ligne | Fichier source | Exemple d'appel en une ligne |
|---|---|---|---|
| Musique d'ambiance | Joue une piste en boucle avec fondus sur le canal musique. | `game/audio/music/` | `play music "audio/music/bgm_low_tension.mp3" fadein 1.0` |
| Effet sonore ponctuel | Joue un SFX sur le canal son sans interrompre la musique. | `game/audio/` | `play sound "audio/sfx_exclamation.mp3"` |
| Doublage court automatique | Déduit l'intention d'une réplique et joue le bark correspondant au personnage. | `game/systems/audio/_dialogue_barks.rpy` | `$ play_dialogue_doublage("lysa", "Ouais. Super.")` |
| Génération des SFX indispensables | Synthétise au premier lancement les sons système manquants afin d'éviter les erreurs d'assets. | `game/systems/audio/_sfx_bootstrap.rpy` | `$ _sfx_bootstrap()` |
| Rupture audio horrifique | Coupe brutalement la musique avec un impact inversé puis restaure son volume de façon progressive. | `game/motion_design/scene_visuals.rpy`, `game/audio/sfx_audio_drop.wav` | `$ horror_audio_cut(duration=0.42, restore_volume=0.75)` |
| Musique horrifique ralentie | Bascule en fondu vers une variante réellement ralentie et assombrie de la musique courante. | `game/motion_design/scene_visuals.rpy`, `game/audio/music/bgm_cold_metadata_slow.mp3` | `$ horror_music_slow()` |
| Canal d'effets de mise en scène | Canal `kd_fx` (mixeur SFX) utilisé par les cut-ins, panneaux et ouvertures de séance, sans couper les SFX de scène. | `game/kd_staging.rpy` | `play kd_fx "audio/sfx_interrupt_impact.wav"` |
| Couches sonores de bande-annonce | Superpose plusieurs impacts/risers grâce aux canaux dédiés `trl_sfx2`, `trl_sfx3` et `trl_amb`. | `game/trailer/version_2_1_trailer_kit.rpy` | `play trl_sfx2 "audio/trailer/trl_impact_deep.wav"` |

### Bibliothèque musicale disponible

| Nom | Description en une ligne | Fichier source | Exemple d'appel en une ligne |
|---|---|---|---|
| Menu principal | Thème du menu principal. | `game/audio/music/main_menu.mp3` | `play music "audio/music/main_menu.mp3" fadein 1.0` |
| Déclin du monde | Ambiance sombre et ample pour crise ou enquête. | `game/audio/music/bgm_world_decline.mp3` | `play music "audio/music/bgm_world_decline.mp3" fadein 1.0` |
| Distance non dite | Ambiance relationnelle retenue. | `game/audio/music/bgm_unsaid_distance.mp3` | `play music "audio/music/bgm_unsaid_distance.mp3" fadein 1.0` |
| Système outrepassé | Tension technologique. | `game/audio/music/bgm_system_override.mp3` | `play music "audio/music/bgm_system_override.mp3" fadein 1.0` |
| Matin néon doux | Ambiance matinale légère. | `game/audio/music/bgm_soft_neon_morning.mp3` | `play music "audio/music/bgm_soft_neon_morning.mp3" fadein 1.0` |
| Routine calme | Quotidien posé. | `game/audio/music/bgm_quiet_routine.mp3` | `play music "audio/music/bgm_quiet_routine.mp3" fadein 1.0` |
| Tension basse | Suspense discret. | `game/audio/music/bgm_low_tension.mp3` | `play music "audio/music/bgm_low_tension.mp3" fadein 1.0` |
| Atmosphère introspective | Fond émotionnel pour réflexion ou débrief. | `game/audio/music/bgm_introspective_atmosphere.mp3` | `play music "audio/music/bgm_introspective_atmosphere.mp3" fadein 1.5` |
| Assemblée fatale | Thème de confrontation et de débat majeur. | `game/audio/music/bgm_fatal_assembly.mp3` | `play music "audio/music/bgm_fatal_assembly.mp3" fadein 1.0` |
| Élan amoureux | Thème romantique ou chaleureux. | `game/audio/music/bgm_fallin_love.mp3` | `play music "audio/music/bgm_fallin_love.mp3" fadein 1.0` |
| Métadonnées froides | Ambiance analytique, distante et technologique. | `game/audio/music/bgm_cold_metadata.mp3` | `play music "audio/music/bgm_cold_metadata.mp3" fadein 1.0` |
| Désir prudent | Intimité hésitante. | `game/audio/music/bgm_careful_wanting.mp3` | `play music "audio/music/bgm_careful_wanting.mp3" fadein 1.0` |
| Calme, pas paix | Accalmie ambiguë qui conserve une tension sous-jacente. | `game/audio/music/bgm_calm_not_peace.mp3` | `play music "audio/music/bgm_calm_not_peace.mp3" fadein 1.0` |
| Pulsation horrifique | Variante ralentie et grave pour poursuites dans les conduits et présence invisible. | `game/audio/music/bgm_horror_pulse.mp3` | `play music "audio/music/bgm_horror_pulse.mp3" fadein 1.0` |
| Révélation horrifique | Variante très ralentie du déclin du monde pour découverte d'un corps ou d'un double. | `game/audio/music/bgm_horror_reveal.mp3` | `play music "audio/music/bgm_horror_reveal.mp3" fadein 1.0` |
| Réunion sous tension | Variation resserrée d'Assemblée fatale pour confrontation collective. | `game/audio/music/bgm_tense_meeting.mp3` | `play music "audio/music/bgm_tense_meeting.mp3" fadein 1.0` |
| Épilogue froid | Variation ralentie de Calme, pas paix pour une conclusion faussement apaisée. | `game/audio/music/bgm_epilogue_cold.mp3` | `play music "audio/music/bgm_epilogue_cold.mp3" fadein 2.0` |

### Bibliothèque de SFX disponible

| Nom | Description en une ligne | Fichier source | Exemple d'appel en une ligne |
|---|---|---|---|
| Alertes et UI | Bips, annonce, alerte Kami, question et exclamations normales ou horrifiques. | `game/audio/sfx_beep.mp3`, `sfx_announce.mp3`, `sfx_kami_alert.wav`, `sfx_question.mp3`, `sfx_exclamation.mp3`, `sfx_exclamation_horror.mp3` | `play sound "audio/sfx_kami_alert.wav"` |
| QTE et mini-jeu | Validation, erreur, démarrage de mini-jeu et victoire. | `game/audio/sfx_qte_hit.wav`, `sfx_qte_miss.wav`, `sfx_minigame_start.mp3`, `sfx_victory.mp3` | `play sound "audio/sfx_qte_hit.wav"` |
| Vote | Sons dédiés aux bulletins Pour, Contre et Abstention. | `game/audio/sfx_vote_pour.wav`, `sfx_vote_contre.wav`, `sfx_vote_abstention.wav` | `play sound "audio/sfx_vote_pour.wav"` |
| Impacts et objets | Balle, coup sourd, métal, papier, porte, coups frappés, laser, chute et craquement. | `game/audio/sfx_balle.mp3`, `sfx_thud.mp3`, `sfx_metal_clank.mp3`, `sfx_paper.mp3`, `sfx_door.mp3`, `sfx_knock.mp3`, `sfx_laser_canon.mp3`, `sfx_drop.mp3`, `sfx_creak.mp3` | `play sound "audio/sfx_metal_clank.mp3"` |
| Corps et mouvement | Respiration, cœur, course, râle, douche et applaudissements. | `game/audio/sfx_breath.mp3`, `sfx_heartbeat.mp3`, `sfx_run.mp3`, `sfx_rale.mp3`, `sfx_shower.mp3`, `sfx_clap.mp3` | `play sound "audio/sfx_heartbeat.mp3"` |
| Glitch et tension | Statique, grésillement, glitch, tambour, cliquetis et mauvaise blague. | `game/audio/sfx_static.mp3`, `sfx_gresillement.mp3`, `sfx_glitch.mp3`, `sfx_tambour.mp3`, `sfx_clim.mp3`, `sfx_bad_joke.mp3` | `play sound "audio/sfx_glitch.mp3"` |
| Horreur sensorielle | Ajoute chute audio inversée, acouphène et frottement métallique ralenti pour les scènes de conduit et de perte de contrôle. | `game/audio/sfx_audio_drop.wav`, `game/audio/sfx_tinnitus.wav`, `game/audio/sfx_duct_scrape.wav` | `play sound "audio/sfx_duct_scrape.wav"` |
| Transition de jour | Ponctue les cartes de jour et de chapitre. | `game/audio/sfx_day_transition.wav` | `play sound "audio/sfx_day_transition.wav"` |
| Kit cinématique | Risers, impacts, braam, drone, heartbeat, glitches, swoosh, ticks et alarmes pour montages. | `game/audio/trailer/` | `play sound "audio/trailer/trl_braam.wav"` |

## Mécaniques de dialogue

| Nom | Description en une ligne | Fichier source | Exemple d'appel en une ligne |
|---|---|---|---|
| Dialogue personnage | Utilise les personnages dynamiques, guillemets, autofocus, noms révélables et image tags ; le nom s'affiche dans la couleur signature du personnage (`KD_CHARACTER_COLORS`). | `game/script.rpy`, `game/screens.rpy`, `game/kd_staging.rpy` | `lysa blase "Ouais. On avance."` |
| Pensée de Noam | Affiche une pensée courte avec le style narratif dédié. | `game/script.rpy` | `think "Je suis épuisé."` |
| Narration / voix off | Conserve le plan courant (pas de dézoom à chaque pensée) ; revient au plan large seulement après un changement de lieu ou si le dernier locuteur a quitté la scène. | `game/script.rpy` | `n "Le couloir est vide."` |
| Animation de ponctuation | Réservée aux vrais éclats : `?!`, `!!`, `!!!` et répliques criées en MAJUSCULES déclenchent liseré, secousse et son ; un simple `!` ou `?` ne déclenche plus rien. | `game/motion_design/dialogue_animations.rpy` | `mara colere "Tu plaisantes ?!"` |
| Choix standard | Affiche le menu Ren'Py stylisé pour deux ou trois perspectives non binaires. | `game/screens.rpy` | `menu: "Observer": $ choix = "observer"` |
| Choix critique | Remplace le menu standard pour une décision majeure de 2 à 4 options. | `game/ui/critical_choice.rpy` | `menu (screen="critical_choice", noam_expr="peur"):` |
| Réplique de Kami avec expression | Affiche automatiquement le décor de diffusion et la pose ; sur un plateau de procès actif, la même syntaxe change la pose de l’écran géant. | `game/motion_design/kami_diffusion.rpy`, `game/motion_design/kd_trial_stage.rpy` | `kami taquin "Vous avez fini ?"` |
| Diffusion plein écran dirigée | Rejoue l'ancien changement de décor de la réplique et maintient l'écran entre les réactions ; les variantes conservées gardent fondu, secousse, HUD et transformations du souvenir ou de la chaleur. | `game/motion_design/kami_diffusion.rpy` | `kami taquin "J'écoute." (diffusion="plein_ecran")` |
| Repli de diffusion au Conclave | Choisit le moniteur si le procès est actif, sinon une vraie diffusion plein écran ; `moniteur` n'ajoute pas de repli. | `game/motion_design/kami_diffusion.rpy`, `game/motion_design/kd_trial_stage.rpy` | `kami professeur "Passons au vote." (diffusion="conclave")` |
| Diffusion de Kami | Affiche Kami sur un fond expressif et réserve `bc_show` aux interlocuteurs qui lui répondent. | `game/transform.rpy` | `scene bg_diffusion_taquin; show screen kami_broadcast_ui; kami "Oh."; $ bc_show("noam", "inquiet")` |
| Codex dans les dialogues | Détecte, débloque et rend cliquables les termes connus à l'intérieur du texte affiché. | `game/codex.rpy` | `noam "Le Conclave a encore changé les règles."` |
| Choix de dialogue à statistiques | Conditionne certaines réponses à un niveau de statistique et distribue les gains associés. | `game/stat_dialogues.rpy` | `call play_stat_dialogue("d8")` |
| Barks vocaux | Sélectionne automatiquement une intention vocale courte à partir du texte et du locuteur. | `game/systems/audio/_dialogue_barks.rpy` | `$ play_dialogue_doublage("mara", "Non mais sérieux.")` |

## Écrans et interfaces réutilisables

| Nom | Description en une ligne | Fichier source | Exemple d'appel en une ligne |
|---|---|---|---|
| Tablette — accueil animé | Superpose les quatre étapes PNG avec fondus croisés, signale les messages en attente et ouvre les applications Messagerie et Profils ainsi que les boutons EXIT et Discord. | `game/ui/tablet_home.rpy` | `show screen tablet_home` |
| Tablette — messagerie scénarisée | Affiche jusqu’à quatre derniers messages révélés en lignes à hauteur naturelle dans une zone défilante ; portraits, titre du correspondant, statut, viewport et indication de progression repositionnés selon la capture annotée sur le plan commun incliné à 9,3° ; conserve la progression au clic. | `game/messenger.rpy`, `game/images/ui/tablette/tablette_messagerie.png`, `game/ui/tablet_home.rpy` | `call messenger_play("kael", "kael", [("kael", "Noam ? T'es là ?"), ("noam", "Ouais.")])` |
| Tablette — profils des représentants | Charge sur la vitre inclinée une fiche compacte avec portrait équipé, identité, liens, citation, sélection des douze représentants, accès à la garde-robe et pouces redessinés au premier plan. | `game/systems/systems_profiles_codex.rpy`, `game/ui/tablet_home.rpy`, `game/images/ui/tablette/tablette_pouce.png` | `show screen tablet_profiles` |
| Tablette — statistiques | Présente les cinq stats et leur progression en jauges segmentées. | `game/systems/stats_system.rpy` | `show screen tablet_stats` |
| Tablette narrative du jour 1 | Interaction terminal scénarisée propre au réveil et à l'amendement. | `game/ui/day1_interface.rpy` | `call screen day1_tablet_interaction` |
| Timer dynamique | Compte à rebours persistant, modifiable en direct, avec saut optionnel à expiration. | `game/day0_ui.rpy` | `$ day0_timer_init(m=5, end_label="_TEMPS_ECOULE"); show screen day0_countdown_overlay` |
| Scanner de badge | Séquence interactive de scan d'identité et de validation de sécurité. | `game/day0_ui.rpy` | `call screen day0_security_badge_scan` |
| Téléphone compromis | Écran de téléphone narratif avec messages et prise de contrôle. | `game/day0_ui.rpy` | `call screen day0_phone_override` |
| Registre des commandements | Interface de consultation des règles/commandements du système. | `game/day0_ui.rpy` | `call screen day0_commandments_registry` |
| Sélection des représentants | Écran de sélection et confirmation des représentants. | `game/day0_ui.rpy` | `call screen day0_representative_selection` |
| Formulaire d'amendement | Interface à cartes pour composer et valider un amendement. | `game/ui/day1_interface.rpy` | `call screen day1_amendment_form` |
| Confirmation d'urne | Écran de confirmation dramatique avant dépôt du vote. | `game/ui/day1_interface.rpy` | `call screen day1_urn_confirmation` |
| Codex | Menu de packs, cartes d'entrée, détails, liens et scènes bonus. | `game/codex.rpy` | `call screen codex_menu` |
| Profils | Menu des personnages, affinités, histoire, relations et accès à la garde-robe. | `game/systems/systems_profiles_codex.rpy` | `call screen profiles_menu` |
| Garde-robe | Prévisualise et équipe une tenue et des accessoires pour un profil donné. | `game/systems/systems_profiles_codex.rpy` | `show screen profile_wardrobe("lysa")` |
| Codes promotionnels | Écran de saisie et de validation des codes promotionnels. | `game/systems/systems_profiles_codex.rpy` | `textbutton "Codes promo" action ShowMenu("promo_codes_menu")` |
| Succès | Grille des succès, états verrouillés et détails des récompenses obtenues. | `game/systems/succes.rpy` | `call screen succes_menu` |
| Menu système | Panneau pause dédié : sauvegarde, chargement, préférences, codex et sortie. | `game/screens.rpy` | `call screen system_menu` |
| Écran de fin | Affiche une conclusion KAMI.CORE animée avec le nom de la fin atteinte et un retour au menu principal. | `game/ui/ending_screen.rpy` | `call screen kd_ending_reached("Les Remplaçants", "ENDING 01 // JOUR 20")` |
| Galerie | Affiche CG et vidéos débloquées avec filtres et variantes. | `game/ui/menu.rpy` | `textbutton "Galerie" action ShowMenu("gallery_menu")` |
| Sélection de scènes | Lance les scènes bonus ou relectures disponibles. | `game/ui/menu.rpy` | `textbutton "Scènes" action ShowMenu("scene_select_menu")` |
| Boutique temporaire | Liste les objets, prix, possessions et accès à leur prévisualisation. | `game/systems/kami_shop_events.rpy` | `textbutton "Boutique" action ShowMenu("kami_shop_menu", initial_page=0)` |
| Hub évènements | Centralise l'évènement actif, son statut et l'accès à ses écrans dédiés. | `game/events/seven_questions/event_screens.rpy` | `textbutton "Évènement" action ShowMenu("kami_event_menu")` |
| Roadmap | Arbre par fragments de cinq jours, descendants du nœud frontière, navigation historique et animations locales. | `game/roadmap/roadmap_menu.rpy`, `game/roadmap/roadmap_fragments.rpy`, `game/roadmap/roadmap_interface.rpy` | `call screen roadmap_menu` |
| Carte des routes | Graphe des branches narratives déjà vues par le joueur. | `game/roadmap/story_map.rpy` | `call screen story_map_menu` |

## Effets divers et infrastructure

| Nom | Description en une ligne | Fichier source | Exemple d'appel en une ligne |
|---|---|---|---|
| Plein écran adaptatif | Rend le décor à sa taille réelle, calcule le facteur cover puis découpe au canevas virtuel exact via `KDViewport` (Ren'Py 8.3). Préserve l'alpha des portes et transmet les clics des hotspots avec la géométrie inverse. `cover_screen` partage le même calcul. Les sprites et le HUD ne sont pas redimensionnés par ce viewport. | `game/visuals/camera_geometry.rpy`, `game/scenario/map.rpy`, `game/visuals/scene_backgrounds.rpy` | `scene bg_cafeteria at adaptive_fullscreen` |
| Flou de décor | Remplace le fond courant par sa version floutée sans toucher aux sprites. | `game/script.rpy` | `$ bg_set_blur(True, blur_radius=2.0)` |
| Focus manuel de personnage | Force focus, atténuation du groupe et caméra sur un personnage hors callback de dialogue. | `game/script.rpy` | `$ cinematic_focus("lysa", t=0.30)` |
| Période de la journée | Pilote HUD et éclairage automatique avec une valeur Matin/Après-midi/Soir/Nuit. | `game/ui/day1_interface.rpy`, `game/visuals/scene_backgrounds.rpy` | `$ current_period = "Nuit"` |
| Verrouillage NSFW | Mémorise le choix de contenu adulte et permet de forcer le verrouillage. | `game/script.rpy` | `$ lock_nsfw_content()` |
| Compatibilité anciennes sauvegardes | Conserve des labels, migrations et synchronisations de données persistantes lors des évolutions ; le label de secours J6 Mystère bloque une ancienne entrée non jouable. | `game/script.rpy`, `game/codex.rpy`, `game/scenario/free_time.rpy` | `$ migrate_known_character_names_from_save()` |
| Localisation des textes système | Traduit les libellés dynamiques via le helper commun utilisé par les interfaces. | `game/gui.rpy` | `$ titre_localise = kd_tr("Temps libre")` |

## Procédure de maintenance obligatoire

Pour chaque ajout ou modification future :

1. Lire ce document avant de toucher au dépôt.
2. Chercher d'abord si un outil existant couvre le besoin.
3. Si une mécanique, un effet, un écran ou un point d'entrée public change, mettre à jour son entrée ici.
4. Si un nouvel outil est créé, l'ajouter dans la bonne catégorie avec les quatre champs obligatoires.
5. Vérifier que l'exemple appelle bien l'API publique et que le chemin existe.
6. Mettre à jour la date du dernier audit lorsqu'un recensement complet est refait.

### Dialogues statistiques des jours 11 à 20

- Dix menus intégrés aux journées 11 à 20 via `call play_stat_dialogue("j11")` jusqu'à `j20`.
- Chaque menu contient trois réponses ordinaires (+1 XP, réparties entre les six statistiques) et, si l'enjeu le justifie, une réponse verrouillée donnant une scène supplémentaire sans XP.
- Les sept scènes verrouillées restent courtes et sans modification des branches principales ; ne pas créer d'XP dans leurs labels.
- Toutes les données des menus et tous les labels correspondants se trouvent dans `game/stat_dialogues_11_20.rpy`. La fonction et l'écran communs restent dans `game/stat_dialogues.rpy`.

### Dialogues statistiques des jours 21 à 30

- Dix nouveaux menus via `call play_stat_dialogue("j21")` jusqu'à `j30`, intégrés sur la branche prolongée des jours 21–26, puis la branche du secret des jours 27–30.
- Chaque menu contient trois réponses ordinaires (+1 XP selon la compétence choisie) ; quatre menus ajoutent une réponse conditionnelle sans XP, avec sa courte scène narrative.
- Les fins et branches alternatives qui ne traversent pas ces points d'insertion ne présentent pas ces menus. Ne pas ajouter automatiquement ces choix aux routes de mort, aux variantes d'enquête et aux différentes fins sans vérifier leur contexte narratif.
- Les menus et leurs labels sont définis dans `game/stat_dialogues_21_30.rpy`, qui réutilise le système et l'interface de `game/stat_dialogues.rpy`.


## DLC — Route des Éidons

| Nom | Description en une ligne | Fichier source | Exemple d'appel en une ligne |
|---|---|---|---|
| Détection d'extension | Détermine si le pack narratif est présent dans l'installation (pas de déverrouillage par `persistent`). | `game/dlc/catalog.rpy` | `if kd_dlc_unlocked("doppelganger_routes"):` |
| Menu DLC | Affiche les extensions et leur statut d'installation dans le menu principal. | `game/dlc/catalog.rpy` | `ShowMenu("kd_dlc_menu")` |
| Notification de route verrouillée | Informe qu'une branche demande le pack et revient au choix initial. | `game/dlc/catalog.rpy` | `call screen kd_dlc_locked_notice` |
| Relance QTE gratuite | Permet de rejouer la confrontation J20 pour atteindre la fin offerte sans DLC. | `game/dlc/catalog.rpy` | `call screen kd_dlc_qte_retry` |
| Distribution DLC | Classe les scripts DLC hors de la distribution de base et les empaquette séparément. | `game/dlc/catalog.rpy` | `build.package("doppelganger-routes", "zip", "kd_doppelganger_routes", dlc=True)` |

| Prolongement de la fin gratuite | Propose au possesseur du pack de visionner « La peau des autres » après la fin offerte J20. | `game/dlc/catalog.rpy` | `call screen kd_dlc_extend_j20` |
| Bouton de fin configurable | Personnalise le libellé du bouton de sortie afin de proposer la suite DLC après la fin gratuite. | `game/ui/ending_screen.rpy` | `call screen kd_ending_reached("Derrière la grille", "FIN GRATUITE // JOUR 20", button_text="CONTINUER")` |

| Bande-annonce du DLC « Les autres vies » | Cinématique publique sans spoilers, lançable depuis le catalogue DLC. | `game/dlc_doppelganger_trailer.rpy` | `call kd_dlc_doppelganger_trailer` |

| Lien Steam du dossier DLC | Ouvre une recherche Steam sur Kami's Desires tant que l'URL définitive du produit n'est pas connue. | `game/dlc/catalog.rpy` | `Function(renpy.open_url, KD_DLC_STEAM_URL)` |


## Animations expressives de visual novel — kit VN Video Motion (19 novembre 2026)

**Source :** `game/kd_vn_video_motion.rpy`. Ces effets sont **ponctuels** (opt-in) et viennent compléter `showGroup`, l'autofocus, `close_up`, `cutin`, `reactions` et les animations de ponctuation : ne pas les déclencher à chaque réplique.

| Effet | Usage narratif | Appel |
|---|---|---|
| Entrée gauche (`kd_vn_slide_left`) | Arrivée brusque d'un intervenant depuis la gauche | `call kd_vn_entrance("lysa", "neutre", "left")` |
| Entrée droite (`kd_vn_slide_right`) | Réponse / arrivée depuis la droite | `call kd_vn_entrance("elias", "neutre", "right")` |
| Apparition pop (`kd_vn_pop`) | Personnage qui surgit au centre, surprise comique | `call kd_vn_entrance("elen", "joie", "center")` |
| Rebond vertical (`kd_vn_bounce`) | Petit sursaut comique ; transform réutilisable sur une image | `show elen joie at kd_vn_bounce` |
| Gros plan réaction (`kd_vn_reaction`) | Surprise, colère, panique ; isoler une réaction méritée | `call kd_vn_reaction("ryn", "colere", "#ff9c55")` |
| Impact / flash CG (`kd_vn_cg_impact`) | Rupture brutale juste **avant** une CG déterminante | `call kd_vn_cg_impact("#ffffff")` |

**Directives d'intégration :**
- Choisir **1 ou 2 accents maximum par séquence importante**, et jamais un effet à chaque réplique. Préserver les scènes calmes, les silences et les moments d'horreur fondés sur l'absence de mouvement.
- Faire l'entrée **avant** le `showGroup` du personnage ; l'entrée utilise un overlay temporaire puis le système de groupe reprend les sprites. Ne pas la lancer lorsque le personnage est déjà à l'écran.
- Le gros plan doit correspondre à une expression existante du personnage et à une réaction effectivement marquante ; éviter les répliques ordinaires et les simples points d'exclamation.
- Placer l'impact CG avant une vraie rupture de cadrage ou une révélation, jamais sur chaque changement de décor. La scène suivante reste explicitement pilotée par le scénario.
- Les labels d'effet court-circuitent le saut de texte (`renpy.is_skipping()`), n'altèrent ni les flags, ni les choix, ni la caméra. Ne pas déclencher ces effets au milieu des mini-jeux ou des écrans interactifs.
- Les animations sont prévues pour Ren'Py 8.3.x ; **lint et test en jeu indispensables** après chaque passe d'intégration. Les appels doivent conserver l'indentation des labels et branches existants.

## Outils de contrôle de la refonte J4+

| Nom | Description en une ligne | Fichier source | Exemple d'appel en une ligne |
|---|---|---|---|
| Contrats de continuité de la refonte | Compare les flags, conditions, labels et appels suivis des 50 fichiers de journées au commit de départ ; signale les écarts à examiner sans remplacer le lint Ren'Py. | `tools/refonte_inventory.py`, `docs/refonte/baseline.json` | `python tools/refonte_inventory.py --check` |


## Procès de Tomas et assaut (DLC, J26–J30)

| Nom | Description en une ligne | Fichier source | Exemple d'appel en une ligne |
|---|---|---|---|
| Procès de classe de Tomas (sept phases) | Sept débats Réfutation successifs, avec reconstitution et crédibilité de Noam selon les réussites ; la dernière phase accepte deux associations valides et une seule révèle la route cachée. | `game/dlc/doppelganger_routes/scenario/tomas_trial_rework.rpy` | `call kd_tomas_round("kd_tomas_p7")` |
| Contre-enquête secrète | Quatre réfutations et une reconstitution confrontent le rapport public, les validations, la remise du matériel et le message de Tomas ; la réussite de la contradiction initiale ouvre la route cachée sans condition de score. | `game/dlc/doppelganger_routes/scenario/tomas_trial_rework.rpy` | `call kd_tomas_secret_round("kd_tomas_s1")` |
| Carte de crise du Conclave | Trois groupes à retrouver dans un ordre libre, avec suivi des visites et progression vers l’évacuation ; aucun chrono ni asset graphique supplémentaire. | `game/dlc/doppelganger_routes/scenario/tomas_trial_rework.rpy` | `call screen kd_tomas_emergency_map(kd_tomas_crisis_checked)` |
| Alerte rouge de l’assaut | Filtre rouge à pulsations lentes, renforcé en phase critique (`kd_tomas_pressure >= 3`), et état d’alerte affiché. Nettoyage à la fin de la séquence. | `game/dlc/doppelganger_routes/scenario/tomas_trial_rework.rpy` | `show screen kd_tomas_alarm_overlay; hide screen kd_tomas_alarm_overlay` |
| Nœud narratif secret | Masque totalement un nœud de roadmap avant sa découverte (hors mode développeur). | `game/roadmap/roadmap_menu.rpy` | `"hidden_until_discovered": True` |

Le score `kd_tomas_trial_successes` module les prises de parole ; il ne verrouille jamais la bifurcation cachée. Le moteur renvoie le fragment effectivement utilisé en cas de réussite. En phase 7, le résultat `annexe` ouvre la contre-enquête ; l'autre association correcte ou un échec conduit à la détention de Sael. Une fois la contradiction cachée établie, les échecs ultérieurs sont rattrapés par les témoignages et ne rétablissent pas arbitrairement l'accusation de Sael. Les anciens scénarios J27–J30 ont été supprimés ; leurs labels de réveil et variables historiques sont conservés dans la refonte pour la continuité. Les sauvegardes effectuées à l'intérieur des anciennes scènes ne sont pas garanties.

| Recherche de Nyra (J28) | Exploration des couloirs natifs et de trois salles, suivi de la progression, messagerie et découverte à la porte ; sans points d’action ni nouveau choix majeur. | `game/dlc/doppelganger_routes/scenario/tomas_trial_rework.rpy` | `show screen kd_tomas_search_hint` |

Le J29 de la branche Sael réexamine obligatoirement la déposition et la fiche originale de remise du matériel. La découverte d’une contradiction ne prouve pas à elle seule l’identité de l’assassin ; les documents et la rectification sont conservés pour le retour. Les deux autres fins conservent leur bifurcation unique lors de la libération de Nyra et leur destination respectivement vaisseau pirate / Keyper. Aucun asset graphique ni audio ajouté.


## Polissage cinématographique J4–J6

| Nom | Description | Fichier source | Exemple |
|---|---|---|---|
| Cadrage de CG | Zoom ancré sur une illustration existante. | `game/motion_design/kd_scene_polish.rpy` | `scene bg_cg036 at adaptive_fullscreen, kd_cg_frame(.5,.45,1.0,1.08,2.8)` |
| Lumière contextuelle | Nuit, fête, panne pulsée, secours; limitée à la journée et période, sans teinter le HUD. | `game/motion_design/kd_scene_polish.rpy`, `game/visuals/scene_backgrounds.rpy` | `$ kd_set_light("emergency")` puis `$ kd_set_light()` |
| Portrait interlocuteur animé | Réaction ponctuelle du portrait bc_show selon expression. | `game/transform.rpy`, `game/motion_design/kd_scene_polish.rpy` | `$ bc_show("iris", "colere", reaction="anger")` |
| Porte contextuelle | Adapte son et durée à l'ambiance et aux états sensoriels ; libère le directeur et les verrous de caméra, remet le plan fixe avant les trois images d'ouverture. | `game/scenario/map.rpy` | `call MAYBE_PLAY_SCRIPTED_DOOR("chambre", "bg_chambre")` |
| États sensoriels | Flou décroissant, dérive d'ivresse, douleur sur décor ou CG. | `game/motion_design/kd_scene_polish.rpy` | `scene couloir_cafeteria at adaptive_fullscreen, kd_sensory_drift()` |
| Glitch portrait Kami | Déplacements/variations d'opacité du calque transparent de Kami uniquement, niveaux 0 à 4. | `game/motion_design/kami_diffusion.rpy`, `game/motion_design/kd_scene_polish.rpy` | `$ kd_set_kami_glitch(3)` puis `$ kd_set_kami_glitch(0)` |
| Réaction silencieuse | Mouvement discret chez un auditeur visible à la prochaine réplique indiquée; la sortie dirigée nettoie aussi le groupe en mode désactivé ou accéléré. | `game/motion_design/kd_scene_polish.rpy`, `game/script.rpy` | `$ kd_listen("ryn", "sael", "suspicion")` |
| Réinitialisation | Efface les états locaux de polissage. | `game/motion_design/kd_scene_polish.rpy` | `$ kd_polish_reset()` |

## Intégration du polissage J10–J12 (route Éidons)

| Nom | Description | Fichier source | Exemple |
|---|---|---|---|
| Mirage thermique progressif J10 | Réutilise le shader thermique avec une amplitude croissante selon les relais déjà inspectés, quel que soit leur ordre ; conserve le couloir chaud et le malaise final spécifiques. | `game/motion_design/kd_j10_heat.rpy`, `game/scenario/10_0_1_1.rpy` | `scene bg_archive at adaptive_fullscreen, j10_heat(0.0022 + 0.00055 * len(j10011_relays_checked))` |
| P&C nocturne J12 | Le même écran et les mêmes zones retournent une cible à une boucle unique ; les trois indices minimum restent obligatoires pour sortir. Les cadrages utilisent les décors existants, sans déformer les masques de clic. | `game/scenario/12_0_1_1.rpy` | `jump _12_0_1_1_PNC_BOUCLE` |

Le directeur de dialogue est désactivé avant les cut-ins, les interfaces de mini-jeu et la caméra manuelle du malaise. Le débat PARADOX conserve ses trois phases, ses résultats et son calcul de vote ; la direction visuelle des branches ne donne aucun avantage à une position. Aucun nouvel asset graphique ou sonore, aucune nouvelle interface.

## Intégration du polissage J13–J15 (route Éidons)

| Nom | Description | Fichier source | Exemple |
|---|---|---|---|
| Découverte du dessin J13 | Les quatre différences du verso du dessin gardent leurs zones, leur ordre libre et leurs réactions ; bruitage de papier discret sur les trois premières catégories et impact horrifique inchangé pour la cicatrice. | `game/minijeu/sept_differences_j13.rpy` | `play sound "audio/sfx_paper.mp3" volume 0.28` |

Le polissage J13–J15 réemploie le directeur de dialogue, les cadrages de CG, les états nocturnes et sensoriels, ainsi que les portraits de diffusion. La réminiscence J14 conserve le noir et l'acouphène, sans matérialiser le souvenir dans la pièce. Le montage mnésique J15 et les scènes de réminiscence archivées restent inchangés. Aucun nouvel écran, menu, asset ou changement de règles.

## Intégration du polissage J16–J18 (route Éidons)

| Nom | Description | Fichier source | Exemple |
|---|---|---|---|
| Conduits en vue subjective | Retire les sprites debout des passages étroits ; conserve le faisceau automatique, le décor réel, les indices et les dialogues. Les personnages réapparaissent dans les espaces praticables. | `game/scenario/17_0_1_1_0.rpy`, `game/scenario/18_0_1_1_0.rpy`, `game/motion_design/scene_visuals.rpy` | `$ flashlight_on()` puis `$ flashlight_off()` |
| Révélation de la salle cachée | CG046 dans la pénombre, sans flash blanc ; caméra réinitialisée avant l'inspection existante, dont les zones et la progression restent intactes. | `game/scenario/18_0_1_1_0.rpy` | `scene bg_cg046 at adaptive_fullscreen, kd_night_cg, kd_cg_frame(.50,.47,1.0,1.055,2.4)` |

Le réveil J16 conserve son animation spécifique, le minijeu de réfutation et la révélation M16. Les échanges entre représentants pendant l'ultimatum J17 reviennent au décor de la cafétéria. Les effets de caméra et d'éclairage sont nettoyés avant les interfaces interactives et en sortie des conduits. Aucun nouvel asset ou écran.

## Intégration du polissage J19–J21 (route Éidons)

| Nom | Description | Fichier source | Exemple |
|---|---|---|---|
| QTE de poursuite et confrontation | Suspend la vignette de danger et la lampe pendant les tracés, restaure les effets après récupération du résultat ; paramètres et conséquences inchangés. | `game/scenario/19_0_1_1_0.rpy`, `game/scenario/20_0_1_1_0.rpy`, `game/dlc/doppelganger_routes/scenario/21_0_1_1_0_1.rpy` | `$ danger_off()` avant `call trace_qte_sequence(...)` |
| Dialogue depuis le lit | Noam attaché n'est pas affiché debout ; Lysa et Sael sont cadrées depuis son point de vue, et les observations utilisent les décors existants. | `game/scenario/20_0_1_1_0.rpy` | `$ showGroup([("lysa","blase",.32),("sael","neutre",.72)])` |
| Distinction des deux Noam | Utilise le tag d'image existant `dg_noam` dans le face-à-face, sans nouvelle texture ; le double ligoté reste hors champ hors CG pour ne pas le représenter debout. | `game/dlc/doppelganger_routes/scenario/21_0_1_1_0_1.rpy`, `game/visuals/images.rpy` | `show dg_noam fatigue at j21_dg_noam_approach(0.96)` |

Le polissage conserve les choix, les fins, les déverrouillages et les animations spécifiques des révélations ; les quatre fins DLC conservent leurs écrans et leurs intitulés. Le nettoyage des effets (caméra, danger, lampe et volume) précède les écrans de fin. Aucun écran ni ressource ajoutés.


## Édition évolutive — information publique

| Écran / mécanique | Description | Source | Appel |
|---|---|---|---|
| Information premier lancement | Validation persistante et présentation des mises à jour gratuites / extensions payantes. | `game/ui/kd_evolution.rpy` | `call screen kd_evolution_information(first_launch=True)` |
| Convergence transparente | Explique le passage à une autre chronologie et offre un retour au menu. | `game/roadmap/unfinished_route_redirect.rpy` | `call screen kd_route_vote_convergence("j03_trade")` |
| Statuts des choix | Distingue la publication future, le DLC et la disponibilité. | `game/ui/critical_choice.rpy` | `menu (screen="critical_choice", cc_targets=...):` |
| Informations du menu | Affiche la nature évolutive du jeu et les ajouts visibles depuis la visite précédente. | `game/ui/kd_evolution.rpy` | `use kd_evolution_menu_panel` |
| Statistiques du catalogue | Compte les nœuds jouables recensés et découverts ; exclut les ébauches et les DLC absents. | `game/ui/kd_evolution.rpy` | `$ evolution_stats = kd_evolution_stats()` |

Maintenance : retirer les IDs de `KD_EVOLUTION_PENDING_NODES` uniquement après validation de la route concernée. Les notifications reposent sur les nouveaux IDs du catalogue, pas sur une date promise. Les découvertes ne restaurent pas automatiquement un état narratif futur : la reprise via roadmap doit être configurée et testée séparément. Textes FR/EN/ZH/PT intégrés au dictionnaire KD_EVOLUTION_TEXT.

La sélection FR/EN/ZH/PT est disponible dès le premier écran. La présentation est consultable depuis À propos.


## Introduction commerciale — Infinara

| Écran / mécanique | Description | Source | Appel |
|---|---|---|---|
| Préchargement natif Infinara | Affiche le logo du studio pendant le démarrage réel du moteur ; image hors archive RPA. | `game/presplash.png`, `game/options.rpy` | Détection automatique par Ren'Py au lancement. |
| Introduction commerciale | Trois cartons animés en 7 secondes : studio, fiction, titre et narration évolutive ; saut au clic, à Entrée ou Échap. Les repères indiquent les cartons et non un pourcentage de chargement. | `game/ui/kd_commercial_boot.rpy` | `call screen kd_commercial_boot` depuis `label splashscreen`. |

Le splash ne modifie ni les sauvegardes ni la validation persistante de l'édition évolutive. Cette dernière reste requise après le splash normal. Le chemin de capture trailer est conservé. Les textes de l'introduction et le rappel dans À propos sont localisés en FR/EN/ZH/PT. Le préchargement natif réutilise le blob du visuel Infinara existant. Aucun nouveau graphisme n'est requis.


## Correctifs de continuité narrative I.1.2

| Nom | Description | Fichier source | Exemple d'appel |
|---|---|---|---|
| Archive recadrée du J15 | L'image `bg_cg041` exclut le lit de l'ancien visuel nocturne ; scénario, minijeu et galerie réutilisent le même cadrage. L'original graphique reste dans le dépôt. | `game/visuals/scene_backgrounds.rpy`, `game/investigation_system.rpy`, `game/ui/menu.rpy` | `call investigation_video_run("noam_room", "bg_cg041", True)` |
| Secours J6 Mystère | Intercepte une ancienne entrée vers le chapitre non publié, affiche une explication et revient au menu sans déverrouiller la route. | `game/scenario/5_0.rpy`, `game/ui/critical_choice.rpy`, `game/roadmap/story_map.rpy` | `jump _6_0_0_REVEIL_CHAMBRE` (compatibilité seulement) |


## Archives des fins et reprise narrative

| Nom | Description | Fichier source | Exemple d'appel |
|---|---|---|---|
| Registre des fins | Identifiants stables, numéros, titres localisés, CG et nœuds de roadmap ; les entrées DLC restent dans le pack. | `game/ui/ending_registry.rpy`, `game/dlc/doppelganger_routes/endings.rpy` | `$ kd_ending_record("free_grille")` |
| Archives des fins | Collection persistante de deux fins de base et des fins de chaque DLC, compteurs indépendants, dossiers classifiés et relecture des conclusions réellement parcourues. | `game/ui/ending_screen.rpy` | `ShowMenu("kd_ending_archive")` |
| Point de reprise narratif | Enregistre l'état complet Ren'Py dans un emplacement réservé séparé des sauvegardes manuelles et de l'autre édition. | `game/ui/ending_registry.rpy` | `$ kd_ending_checkpoint("j20_knife")` |
| Écran de fin enregistré | Affiche le titre du registre, le compteur, les archives et les actions de reprise ; le bouton Continuer de la fin gratuite reste disponible. | `game/ui/ending_screen.rpy` | `call screen kd_ending_reached(ending_id="free_grille")` |

Les points de reprise sont créés au passage réel dans une scène. Aucun état narratif n'est inventé pour les anciennes sauvegardes. Les titres non découverts sont masqués et la téléportation synthétique aux fins enregistrées est désactivée hors mode développeur. Tester les chargements, la reprise des choix, le jeu gratuit sans DLC et les traductions en Ren'Py avant publication.


## Nettoyage des scripts compilés (développement Windows)

| Nom | Description en une ligne | Fichier source | Exemple d'appel |
|---|---|---|---|
| Nettoyage RPYC | Supprime récursivement les seuls fichiers `.rpyc` sous `game/` et signale les échecs ; fermer Ren'Py avant exécution. | `game/nettoyer_rpyc.bat` | Double-cliquer sur `nettoyer_rpyc.bat`, puis relancer le jeu. |

Outil réservé à la copie de développement contenant les sources `.rpy` ; exclu des distributions commerciales.


## Roadmap dynamique par fragments

| Nom | Description | Fichier source | Exemple d'appel |
|---|---|---|---|
| Moteur des fragments | Index des descendants et jours, géométrie locale mise en cache (24 fragments), arrêt aux jours frontières et réduction de profondeur si densité excessive. | `game/roadmap/roadmap_fragments.rpy` | `$ kd_rm_fragment("day_0")` |
| Roadmap animée | Chronologie verticale, flèches sur les nœuds frontières, retour/avance historique, zoom, découverte et points de reprise. | `game/roadmap/roadmap_interface.rpy` | `call screen roadmap_menu(focus_node_id="day_0")` |

La flèche d'un nœud frontière explore uniquement ses descendants. Les événements du jour frontière sont reportés au fragment suivant ; les fins du dernier jour disponible restent dans le dernier fragment. Les identifiants et dépendances restent dans `ROADMAP_NODES`. Les branches masquées ne sont pas parcourues. Les performances et le rendu doivent être contrôlés en jeu (lint Ren'Py, navigation clavier/manette, sauvegardes, jeu sans DLC).


## Habillage de la roadmap

| Nom | Description | Fichier source | Exemple d'appel |
|---|---|---|---|
| Cartes typées | La couleur identifie le type même verrouillé ou terminé ; dimensions et zoom minimum adaptés à la lecture, ascendance locale mise en évidence. | `game/roadmap/roadmap_fragments.rpy` | `$ kd_rm_node_info("vote_commerce")` |

Le moteur de fragments et ses identifiants restent inchangés. Le défilement est volontairement privilégié au dézoom illisible. Les SVG sont des composants d'interface locaux inclus dans le build. Vérifier la lisibilité et les animations dans le launcher Ren'Py.


| Navigation contextuelle | Ouverture sur J0 depuis le menu principal, sinon sur `current_day` (HUD) et le nœud de la branche active ; retour au fragment parent depuis le nœud d'ancrage. | `game/roadmap/roadmap_fragments.rpy`, `game/roadmap/roadmap_interface.rpy` | `ShowMenu("roadmap_menu")` |

Le registre séparé des divergences et les réactions de Kami ont été supprimés. Les avertissements de convergence et le registre des fins restent disponibles. Les anciens enregistrements persistants de divergences ne sont plus lus ni écrits.


Les Archives des fins affichent une collection par jeu/extension à partir de `KD_DLC_CATALOG`, avec le total public `ending_count` même si l'extension n'est pas installée. Les deux fins de base sont « L'air vient à manquer » (J1) et « Derrière la grille » (J20). Les indices et la liste des points de reprise sont retirés de la galerie ; les sauvegardes techniques restent utilisées pour la roadmap et la relecture. Le compteur persistant d'asphyxies permet de récupérer la fin J1 des anciennes parties.

## Restauration du moteur graphique et correctifs de ressources

| Nom | Description | Fichier source | Exemple d'appel |
|---|---|---|---|
| Cadrage et autofocus historiques | Restauration à l'identique du moteur précédant les trois interventions graphiques récentes : transformations cover, autofocus, directeur, effets de caméra et menu de choix. | `game/script.rpy`, `game/motion_design/dialogue_direction.rpy`, `game/motion_design/scene_visuals.rpy`, `game/motion_design/kd_scene_polish.rpy`, `game/kd_staging.rpy`, `game/screens.rpy` | `scene bg_chambre_iris at adaptive_fullscreen` |
| Ressources DLC | Déclarations uniques du laboratoire, de la cavité et des CG 054–077 dans le pack ; quatre décors historiques restaurés. | `game/dlc/doppelganger_routes/pack.rpy`, `game/visuals/scene_backgrounds.rpy` | `scene bg_laboratoire at adaptive_fullscreen` |

Le moteur et les scripts de mise en scène concernés sont restaurés depuis le commit `7d5bf62a1316f12ffebbfa003eeda11c2ca32f16`. Le recadrage par crop des couches, le hook config.show et le fond de secours supplémentaire ont été retirés. Les autres évolutions (roadmap, archives, fins, outils) ne sont pas annulées. Les défauts de cadrage antérieurs à cette version restent à reproduire dans Ren'Py avant toute nouvelle intervention. Les sauvegardes réalisées pendant les essais de caméra peuvent conserver d'anciens transforms : vérifier d'abord une nouvelle partie ou une sauvegarde antérieure à ces essais. Lint et validation visuelle requis.


## Correctif global du viewport et de la caméra — 10 décembre 2026

- Les deux noms publics `adaptive_fullscreen` et `cover_screen` sont conservés comme fonctions de transformation ; le rendu du décor est indépendant des ATL de mouvement qui l'enveloppent. Aucun cache opaque n'est ajouté derrière la scène.
- Les caméras `bgcam` et `master` n'utilisent plus un trajet global partagé. Le zoom de narration sans sprite est 1.0, les grands groupes conservent désormais l'échelle nominale des sprites et un focus à 1.67 sur le locuteur. Le directeur recadre un nouveau locuteur qui sort du cadre utile d'un plan ordinaire non verrouillé, y compris en mode manuel ; les plans de réaction, subjectifs, de détail et les verrouillages explicites sont conservés.
- Les secousses conservent le cadrage de base et calculent leur débord à partir de leur amplitude. Les ouvertures de porte réinitialisent également les verrous de caméra et le directeur.
- Contrôle géométrique : `python tools/check_camera_geometry.py`. Validation Ren'Py requise : lint, réveil J2 CG012, porte de cafétéria (trois frames), réplique de la brioche, couloirs et hotspots de jour 1, groupes de 2/4/8/12 personnages, CG avec ATL, plans manuels verrouillés, diffusion de Kami, secousses et sauvegarde/chargement. Comparer à 1920×1080 et en fenêtre, y compris avec la caméra souris activée. Les sauvegardes contenant des transforms historiques doivent également être testées depuis un nouveau changement de scène.

### Durcissement de la couverture des décors

Les PNG de la cafétéria, CG012 et les trois images de porte sont au format 1536 × 1024, différent du canevas 1920 × 1080. Les fonds dynamiques, les calques des salles et les frames de porte sont maintenant normalisés à 1920 × 1080 par `kd_native_cover_image` (im.Scale + im.Crop), avec le même calcul CPU que les masques de clic. Le viewport générique effectue le zoom et la découpe dans deux Render distincts et garde l'alpha. Les ressources d'origine ne changent pas. Une ancienne scène déjà affichée dans une sauvegarde ou durant Shift+R peut conserver ses anciens objets de rendu : tester après un changement de salle ou un nouveau lancement.


### Réveil J2 — couverture native de CG012

Le réveil applique son ATL de flou et de zoom à une image préalablement redimensionnée et recadrée par `kd_native_cover_image`, sans passer par le viewport à matrice de rendu. Source : `game/scenario/2_canon.rpy`. Exemple : `scene expression kd_native_cover_image("images/background/cg/bg_cg012.png") as bg_cg012 at day2_polish_wake`. Vérifier visuellement le début, le milieu et la fin du réveil.


### Restauration du plein écran historique — 10 décembre 2026

Les API `adaptive_fullscreen` et `cover_screen` utilisent de nouveau les transforms ATL natifs `fit "cover"`, centrés, tels que dans le commit `7d5bf62a1316f12ffebbfa003eeda11c2ca32f16`. Le viewport Render personnalisé n'est plus utilisé pour les nouveaux affichages ; sa classe reste disponible pour la désérialisation. Les fonds et masques déjà normalisés par `kd_native_cover_image` ainsi que le focus locuteur sont conservés. Source : `game/visuals/camera_geometry.rpy`. Exemple : `scene bg_cafeteria at adaptive_fullscreen`. Validation visuelle et lint requis après redémarrage, depuis une scène nouvellement affichée.

## DLC 2 — Les Dévorés (chronologie après le rejet d'ARCHIVE)

| Nom | Description en une ligne | Fichier source | Exemple d'appel en une ligne |
|---|---|---|---|
| Chronologie gratuite « Les Dévorés » | Enchaîne J16–22 depuis le rejet du J15, indépendamment de L’Origine. | `game/scenario/15_archive_rejet.rpy`, `game/scenario/devoures_common.rpy`, `game/scenario/16_devoures.rpy` à `22_devoures.rpy` | `jump devoures_j16` |
| Provisions individuelles | Compte les petits paquets restants selon le partage J15 et leurs consommations J17–19 ; état local à cette partie. | `game/scenario/devoures_common.rpy`, `game/scenario/16_devoures.rpy` à `19_devoures.rpy` | `$ devoures_provisions -= 1` |
| Fin de journée dédiée | Valide le nœud de la chronologie, nettoie le groupe et utilise la transition de journée existante. | `game/scenario/devoures_common.rpy` | `call devoures_day_end(16)` |
| Recherche des douze chambres | J21, quatre parcours de visite choisis dans l'ordre souhaité ; tous nécessaires avant le rapport, sans blocage par statistique. | `game/scenario/21_devoures.rpy` | `jump devoures_j21_search` |
| Distribution indépendante du DLC 2 | Detection par le label propre au pack ; J23–30 classifiés séparément de L’Origine et de la base. | `game/dlc/catalog.rpy`, `game/dlc/devoures_routes/pack.rpy` | `if kd_dlc_unlocked("devoures_routes"):` |
| Conclusion de la chronologie | Enregistre l'identifiant d'une fin et ouvre l'écran d'archives existant. | `game/scenario/devoures_common.rpy`, `game/ui/ending_registry.rpy`, `game/dlc/devoures_routes/endings.rpy` | `call devoures_finish("devoures_free")` |
| Contrôle des repères du cadenas J17 | Mini-jeu facultatif de trois comparaisons de pictogrammes, reprise sans pénalité et sortie accessible vers la suite narrative. | `game/minijeu/devoures_lock.rpy` | `call devoures_lock_calibration` |

### Réalisation — Les Dévorés

- `game/scenario/devoures_direction.rpy` : décors exclusifs, CG078–080, canal d'ambiance et terminal de ravitaillement.
- J21 : consultation obligatoire du calendrier et des réceptions avant d'enregistrer l'anomalie ; ordre choisi librement.

### Polissage du débat ARCHIVE (J15)

| Mécanique | Description | Source | Exemple |
| --- | --- | --- | --- |
| Formation Conclave | Deux rangées décalées, taille réduite et contraste secondaire plus doux ; opt-in aux onze représentants présents au J15. | `game/transform.rpy`, `game/motion_design/dialogue_direction.rpy` | `$ showGroup(j15_archive_cast(), instant=True, layout="conclave")` |
| Insert documentaire ARCHIVE | Affiche le rapport inaccessible, le texte du scrutin ou le verrouillage de la rédaction au-dessus de la scène, sans modifier le dossier. | `game/scenario/15_archive_rejet.rpy` | `show screen j15_archive_document("rapport")` puis `hide screen j15_archive_document` |
| Vote ARCHIVE | Délai de 20 secondes, option locale sans chronomètre, premier veto dramatisé ; bulletins secrets. | `game/vote_phase3_final.rpy` | `$ renpy.call_screen("vote_screen", duration=20, archive_vote=True)` |
| Réfutation ARCHIVE | Cinq affirmations, fragment d'accès aux données privées, interface adaptée et alternative narrative après échec. | `game/scenario/15_archive_rejet.rpy`, `game/minijeu/refutation.rpy` | `call refutation_run("j15_archive_privacy")` |


### J16 — Les Dévorés (mise à jour du 16 décembre 2026)

| Nom | Description en une ligne | Fichier source | Exemple d'appel |
|---|---|---|---|
| Autofocus classique en coupe synchrone | À chaque nouveau locuteur, installe directement le cadrage cible sur les deux couches, en même temps que l'éclairage ; les plans manuels, les effets de caméra et le plateau de débat conservent leurs mouvements. | `game/script.rpy` | `nyra raison "Je t'attends."` |
| Trajets scénarisés du J16 | Réutilise les couloirs natifs avec destination et objectif explicites (stockage, cafétéria, dortoir) ; la porte affiche le décor de la chronologie active. | `game/scenario/map.rpy`, `game/scenario/16_devoures.rpy` | `$ current_scene_active = "_DEV16_STOCKAGE"` suivi de `call CORRIDOR_NAVIGATION("dortoir")` |
| VERSUS Noam / Ryn (J16) | Débat VERSUS au Conclave sur l'origine du manque de nourriture : 7 propos (5 contradictions de Ryn, 2 répliques de Noam), 10 arguments dont 5 leurres, chronos chevauchants ; victoire à 4 impacts nets (`win_x=1700`), rythme `pace=1.7`. Résultat dans `devoures_j16_versus`. | `game/scenario/16_devoures.rpy`, `game/minijeu/versus.rpy` | `call versus_run("devoures_j16_ryn")` |

Le message de Nyra poursuit le fil ouvert au J15. Le J16 conserve les douze portions publiques, les provisions privées (4 ou 6), le choix de signalement et les premiers symptômes d'Iris. Aucun nouvel écran ni asset. Tester notamment l'alternance Nyra/Noam au stockage, les clics rapides, les groupes et les trois destinations après un rechargement du début de journée. Les sauvegardes prises à l'intérieur d'anciens dialogues modifiés peuvent nécessiter une reprise au début de la journée.
