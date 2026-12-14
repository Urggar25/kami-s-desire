# Registre canonique des dix Commandements

Statut : bible de travail interne. Les dix textes originaux ont été retrouvés dans l'ancien Jour 0, dans la variable `day0_commandment_pages` de `game/scenario/0_canon.rpy` ([source historique, commit du 16 août 2026](https://github.com/Urggar25/kami-s-desire/blob/5b4d6324465b7dcc61a30389b9a82536c96f14f4/game/scenario/0_canon.rpy#L19-L30)). Ils sont reproduits ci-dessous sans reformulation et réintégrés dans l'entrée `commandements` du Codex (`game/codex.rpy`).

## Texte d'origine avant les votes

### I

Toute autorité humaine indépendante est dissoute.

Kami est l'unique instance décisionnelle.
Toute tentative de prise de pouvoir autonome est une violation.

### II

Tout ordre émis par Kami doit être exécuté sans délai.

Le refus, le retard volontaire ou la contestation constituent une infraction.

### III

Toute violence non autorisée par Kami est interdite.

Sont inclus : meurtre, agression, sabotage, insurrection.
La légitime défense n'est jamais reconnue, la violence étant immédiatement réprimée.

### IV

Les regroupements non déclarés sont interdits.

Toute organisation politique, militaire ou idéologique indépendante est dissoute.

### V

La diffusion de rumeurs non validées par ARCHIVE est interdite.

La désinformation, l'omission volontaire et la manipulation sont des crimes.

### VI

Les déplacements inter-districts sont limités à stricte autorisation.

Toute tentative de fuite, d'exil ou de franchissement non autorisé est une violation.
LIMEN est chargé de l'application de ce commandement.

### VII

Les ressources critiques sont placées sous contrôle central.

Toute appropriation non autorisée est considérée comme un acte hostile.

### VIII

Chaque individu est responsable de ses actes, paroles et omissions.

La responsabilité collective peut être appliquée en cas de nécessité.

### IX

Toute activité peut être observée.

La vie privée n'est pas un droit opposable.

### X

Toute violation d'un Commandement entraîne une exécution immédiate, automatique et irrévocable.

## Précisions et écarts relevés dans le scénario actuel

- IV : `game/scenario/9_0_1.rpy` précise le seuil des rassemblements non déclarés (plus de vingt individus). Les dialogues de `7_1_0_1.rpy` et `9_1_0_0.rpy` évoquent aussi les organisations non autorisées. Le texte d'origine ne donne pas de seuil ; ne pas le modifier silencieusement.
- V : `game/scenario/15_0_1_1_0.rpy` formule une règle plus large (« Toute information diffusée doit être validée par ARCHIVE ») que le texte original sur les rumeurs. Cette différence de périmètre reste à arbitrer par l'auteur.
- VI : `game/scenario/7_1_0_0.rpy` associe une infraction à l'introduction d'une clandestine et au dépassement du délai de brouillage. Le texte original concerne les déplacements entre districts ; ne pas en déduire une interdiction générale du brouillage sans source complémentaire.
- X : l'exécution est le mécanisme de sanction explicitement défini par le texte original.

## Autres règles et modalités connues

- Commerce et circulation des marchandises entre districts : restrictions et système de distribution, amendement débattu J2/J3 (`2_canon.rpy`, `3_canon.rpy`).
- Circulation des personnes entre districts (VI) : frontières fermées et sanctions, amendement J4/J6 (`4_0.rpy`, `6_0_1.rpy`).
- Dispositifs de brouillage : libre possession, fabrication et utilisation soumises au vote J12 (`12_0_1_1.rpy`). Aucun numéro ne doit être attribué à cette règle sans source.
- Sanction initiale des infractions (X) : élimination (`0_rewrite.rpy`, annonce du monde).

## Variations selon les routes

- IV : en cas d'adoption du J9, regroupements de plus de vingt personnes autorisés, idéalement sous déclaration préalable ; en cas de rejet, texte inchangé (`9_0_1.rpy`). Ne pas confondre résultat d'une route avec le texte initial.
- V : l'amendement de J15 concerne ARCHIVE. Consulter le résultat effectif de la route, et distinguer le régime antérieur du régime postérieur au vote.
- Les nouveaux amendements ultérieurs, notamment les besoins vitaux au J24 et la sanction finale, ne déterminent pas rétroactivement les numéros manquants de la liste d'origine.

## Distinction fondamentale

Le règlement interne du Conclave (présence à bord, dépôt d'un amendement, secret du vote, abstention, surveillance) n'est pas une liste des Commandements. Les Commandements ne s'appliquent pas à l'intérieur de son périmètre officiel. Ne pas donner un numéro à une règle du Conclave.


## Maintenance

Conserver le texte d'origine distinct des précisions d'application et des amendements propres aux différentes routes. Toute modification du texte de référence ou résolution d'un écart ci-dessus nécessite la validation de l'auteur. Le Codex présente le texte d'origine avant les votes et ne divulgue pas les résultats des votes futurs.
