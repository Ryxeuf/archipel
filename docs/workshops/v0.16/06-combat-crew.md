# v0.16 — Atelier 06 : Équipage et commandement en combat

**Archive reconstituée et enrichie**, pas transcription intégrale. Le référentiel Git est reproduit exactement ; il s'agit lui-même d'une synthèse thématique, non de la liste complète d'origine. Les laboratoires et situations sont reconstitués ou nouveaux. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/COMBAT_CREW.md) · [Spécification](../../specs/V0.16.md) · [Plan de recette](../../specs/V0.16_TEST_PLAN.md).

## Intention et situation
Trois membres doivent tenir navigation, observation et réparation alors qu'un quatrième se repose et qu'une avarie survient.

## Mécanismes, discussion et arbitrages
Réutiliser affectations, fatigue, santé, compétence et mandats v0.15 ; station physique, commandement hybride, verrouillage facultatif, alertes modifient priorité sans bonus magique. Communication interne contextuelle et succession opérationnelle.

## Laboratoire à reproduire
Quatre personnes, trois stations, une indisponible : trois affectations au maximum. Si une tâche nécessite deux personnes, une station concurrente reste vide. Varier fatigue, blessures, priorité et disponibilité ; afficher tâches bloquées et raisons, temps de déplacement vers poste et repos.

## Scénarios de recette
Aucun double poste ; ordre non reçu ne s'exécute pas omniscientement ; succession sans transfert patrimonial ; blessure bloque fonction pertinente ; alertes ne créent pas compétences ; reprise après sauvegarde.

## Référentiel validé conservé intégralement

# Organisation humaine en combat — atelier v0.16 n°6

Statut : conception validée le 9 décembre 2026 ; non implémentée. 54 principes recensés dans l'atelier. Synthèse normative regroupée par thème (pas transcription mot à mot). Les arbitrages de périmètre priment sur les propositions antérieures. Voir [spécification](../specs/V0.16.md) et [recette](../specs/V0.16_TEST_PLAN.md).

## 1. Règles et conséquences

Réutiliser v0.15 : identité, compétences, relations, états ; fonction/responsabilité/affectation/poste distincts, hiérarchie adaptable, cumul de responsabilités sans classe. Préparation progressive, alerte modifie priorités pas statistiques, maintien coûteux. Déplacements réels, réaffectation temporelle, présence distincte de disponibilité, exclusivité des tâches incompatibles.

## 2. Règles et conséquences

Affectation selon compétence/disponibilité/priorité/contexte, contrôle manuel/verrouillage facultatif, profils contextuels, remplaçants réels. Tâches simultanées sur horloge commune, coopération avec contributions/capacité, pas de rendement linéaire automatique. Commandement par objectifs et mandats v0.15 ; arbitrage faisabilité/autorité/urgence/engagements, autonomie locale et initiative.

## 3. Règles et conséquences

Informations issues d'observations et communications ; émission/réception/acceptation/exécution distinctes. Moral distinct de physique et loyauté, psychologie selon événements/personnalité, pas de compétence courage universelle. Autorité/discipline/respect/confiance/loyauté/obéissance distincts ; refus contextualisé sans tirage arbitraire ; conflits collectifs/mutineries progressifs.

## 4. Règles et conséquences

Fatigue par activité, rotations/repos réels ; blessures limitent capacités non compétences, soins mobilisent personnel/temps/ressources. Succession opérationnelle sans propriété ; sauvegarde si personne habilitée, solo/petit équipage. Pratique réelle, politiques déléguées, profils sans bonus, UI tâches/motifs ; retour normal après réévaluation, conséquences humaines/relations persistantes, PNJ mêmes règles, distant fonctionnel, sauvegarde et laboratoire, interventions tracées.

## 5. Arbitrages

Arbitrages : commandement hybride ; affectation automatique par défaut, manuel et verrouillage facultatifs ; observations réelles et transmission interne simplifiée. Pas de téléportation ni partage omniscient. Verrouillage cède à impossibilité physique, pas à une préférence ordinaire non autorisée.

## 6. Contrats et réalisation

Contrat : responsabilité, mandat, poste, affectation, tâche et réservation distincts ; succession selon liste de personnes habilitées aptes, sans nouveau droit patrimonial. Quatre alertes proposées normal/vigilance/alerte/urgence ; aucune tâche de pompe en v0.16.


## Limites
Les présentations et checklists intégrales originales n'ont pas été retrouvées. Aucun test exécuté ; les valeurs d'exemple ne sont pas des barèmes validés. Les arbitrages existants priment.
