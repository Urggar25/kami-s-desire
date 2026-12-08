# Kami’s Desires

Visual novel Ren’Py 8.3.7. Ouvrir la racine du dépôt comme projet dans le lanceur. Après avoir récupéré une réorganisation des scripts, lancer **Force Recompile** afin de ne pas charger d’anciens fichiers compilés.

## Où modifier quoi ?

| Besoin | Emplacement |
| --- | --- |
| Réplique, choix ou embranchement du jeu de base | [Scénario](game/scenario/). Un fichier par journée **et** par branche : J6 `6_0_1` et J6 `6_1_0` restent distincts. |
| Journée ou fin du DLC | [Scénario de l’extension](game/dlc/doppelganger_routes/scenario/). Ne pas déplacer de contenu actif entre le jeu de base et le DLC. |
| Pièces, exploration et temps libre | [Scénario](game/scenario/) : `map.rpy`, `free_time.rpy`, `temps_libres.rpy` et `salles/`. |
| Menus, HUD, choix, tablette | [Interface](game/ui/). Le thème Ren’Py et les écrans de base restent dans `game/gui.rpy` et `game/screens.rpy`. |
| Progression, succès, statistiques, profils, dossiers de vote | [Systèmes](game/systems/). Le [catalogue des mécaniques](MECANIQUES_JEU.md) indique la source de chaque fonctionnalité. |
| Direction des dialogues et effets de scène | [Mise en scène](game/motion_design/). Les registres de sprites et de décors sont dans [Visuels](game/visuals/). |
| Mini-jeu ou événement | [Mini-jeux](game/minijeu/) et [Événements](game/events/). Garder les ressources propres à une activité dans son dossier. |
| Carte des branches | [Roadmap](game/roadmap/) : données et interface de navigation. |
| Traductions | [Localisation](game/tl/). Conserver le miroir du scénario par langue, les identifiants `translate`, les variables et les balises. |
| Démonstrations et bandes-annonces | [Bandes-annonces](game/trailer/). Les anciens scripts avec des labels jouables gardent leur chemin historique. |
| Décors, CG et sprites | [Images](game/images/). Décors narratifs dans `background/scene/`, illustrations de galerie dans `background/cg/`. |
| Musiques, bruitages, voix | [Audio](game/audio/) (musiques et bruitages) et [Doublage](game/sound/doublage/) (voix courtes). |
| Écriture et production | [Documentation](docs/), [fiches des personnages](docs/narration/fiche_personnages.md) et [Story Packs](docs/production/story_packs.md). |
| Outils et versions de travail | [Outils](tools/) et [Archives](archives/), exclus de la distribution. |

## Règles de rangement

- Regrouper les fonctions, écrans et données qui appartiennent **au même système**. Préférer un module cohérent à plusieurs microfichiers, sans mélanger les fonctionnalités indépendantes.
- Laisser les dispositifs Ren’Py qui contiennent des points de reprise jouables à leur chemin historique, sauf migration vérifiée sur des sauvegardes. Ne jamais fusionner les journées pour gagner des fichiers.
- Avant de déplacer des ressources, vérifier les chemins générés par le code, la distribution Web et le paquet DLC.
- Mettre à jour [MECANIQUES_JEU.md](MECANIQUES_JEU.md) quand une source change de chemin. Ne pas ajouter de sauvegarde `.bak` dans `game/`.
- Avant intégration : `python tools/check_layout.py`, puis le lint avec Ren’Py 8.3.7. Tester également une sauvegarde antérieure pour toute migration de scénario ou de label jouable.

Voir les [consignes du dépôt](AGENTS.md).
