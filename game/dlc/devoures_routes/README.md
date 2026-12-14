# Les Dévorés — extension narrative 02

La route gratuite J16–22 reste dans `game/scenario/` ; le présent dossier est réservé à la continuation J23–30. L'extension est installée quand le label `kd_devoures_pack_ready` existe. Cela suit le modèle de droit d'accès par fichiers du jeu et n'est pas une validation de licence serveur.

- `pack.rpy` : indicateur de présence.
- `scenario/23_devoures.rpy` à `30_devoures.rpy` : jours séparés, sans ressources du premier DLC.
- `endings.rpy` : trois conclusions et leurs entrées dans le registre.

**Construction :** la classification de `game/dlc/catalog.rpy` isole `game/dlc/devoures_routes/**` dans le paquet `devoures-routes`. Vérifier que les fichiers rpy/rpyc, et les futures traductions spécifiques du DLC, n'apparaissent pas dans la distribution de base. Nettoyer les compilés périmés avant la construction commerciale.

**Parcours à vérifier :**
1. Rejeter ARCHIVE au J15, partager ou garder les provisions ; vérifier le compteur (4 ou 6) et le passage au J16.
2. J21 : visiter les quatre ensembles de chambres dans un ordre quelconque. Les douze visites sont prises en compte et le rapport est obligatoire.
3. Sans DLC 2, le J22 aboutit à « Une place vide ». Aucun appel au J23. Avec DLC 2, le refus reste disponible et les trois autres décisions poursuivent l'histoire.
4. J26 : trois positions de gouvernance ; vérifier l'effet sur J27–30, et une fin pour chacune.
5. Les quatre configurations d'installation (base, L’Origine seule, Les Dévorés seuls, les deux) conservent leurs routes et collections d'archives propres. Les nœuds DLC 2 ne permettent pas de téléportation hors de leur état narratif.
