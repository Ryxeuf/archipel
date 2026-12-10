# v0.15 — Atelier 07 : Équipages et commandement

**Archive reconstituée et enrichie**, pas transcription intégrale du chat. La liste numérotée du référentiel validé est reproduite telle qu'elle figure dans Git, sans reformulation. Les situations et laboratoires sont des reconstitutions ou exemples nouveaux, jamais présentés comme originaux vérifiés. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/CREW_AND_COMMAND.md) · [Spécification](../../specs/V0.15.md).

## Intention et situation de jeu
Un navire possède quatre marins et trois stations : navigation, vigie, entretien. Le capitaine doit maintenir la navigation pendant qu'un marin se repose.

## Discussion, choix et conséquences
Propriétaire, armateur, capitaine, fonctions, stations et individus distincts ; affectations hybrides automatiques et verrouillables, tâches coopératives, quarts, mandats bornés et cascade non extensible, ordres directs/conditionnels/répétés. Commandement ne transfère pas propriété.

## Laboratoire à reproduire
| Marin | Qualification | Disponible | Affectation |
| --- | --- | --- | --- |
| A | Nav 60 | Oui | Navigation |
| B | Vigie 40 | Oui | Vigie |
| C | Entretien 45 | Non | Repos |
| D | Entretien 25 | Oui | Entretien si prérequis |
Varier disponibilité, capacité stations, priorité et compétence ; aucune double affectation. Mandat 100 PO, 60 engagés, 25 dépensés : reste 15. Révocation libère engagements annulables, aucun remboursement magique.

## Scénarios de recette
Poste sans personne bloque activité correspondante, pas tout navire ; quart remplace marin réel ; ordre hors mandat refusé ; succession de commandement ne change pas titre ; départ physique à escale ; retour sûr préservé.

## Référentiel validé intégral

# Équipages et commandement — atelier 7 de la v0.15

Statut : principes validés par Rémy ; modalités ci-dessous proposées pour réalisation. Voir [référentiel](NPC_AUTONOMY.md) et [spécification v0.15](../specs/V0.15.md). Aucune fonctionnalité n'est déclarée livrée ici.

## Principes validés (37)

- N7-01 Navire considéré comme une organisation humaine, économique et matérielle
- N7-02 Distinction entre propriétaire, armateur, capitaine et équipage
- N7-03 Hiérarchie adaptable à la taille et aux besoins du navire
- N7-04 Fonctions et responsabilités cumulables sans classes imposées
- N7-05 Distinction entre fonction professionnelle et poste de travail physique
- N7-06 Postes de travail avec capacités, équipements et contraintes réelles
- N7-07 Tâches pouvant nécessiter plusieurs personnages en coopération
- N7-08 Modèle générique de tâches partagé entre les différentes activités
- N7-09 Priorités de travail configurables individuellement
- N7-10 Affectation automatique selon compétences, disponibilité, fatigue et responsabilités
- N7-11 Possibilité de privilégier la formation dans l'affectation des tâches
- N7-12 Distinction entre activités personnelles et collectives
- N7-13 Organisation manuelle ou automatique des quarts de travail
- N7-14 Possibilité de naviguer seul avec les contraintes correspondantes
- N7-15 Sous-effectif et sureffectif ayant des conséquences concrètes
- N7-16 Ordres directs, séquentiels, conditionnels et objectifs délégués
- N7-17 Ordres permanents configurables
- N7-18 Délégation encadrée par des mandats explicites
- N7-19 Budgets délégués soumis aux réservations et fonds réellement disponibles
- N7-20 Possibilité de délégation en cascade sans élargissement des autorisations
- N7-21 Mandats révocables, limitables dans le temps et traçables
- N7-22 Arbitrage des ordres contradictoires selon urgence, autorité et faisabilité
- N7-23 Autorité limitée aux domaines de responsabilité
- N7-24 Succession opérationnelle en cas d'indisponibilité du commandement
- N7-25 Succession du commandement distincte de la propriété du navire
- N7-26 Départs et remplacements préservant les identités et patrimoines individuels
- N7-27 Débarquement et changement d'équipage respectant la localisation physique
- N7-28 Modes de gestion manuel, assisté, automatique, délégué et autonome combinables
- N7-29 Possibilité pour le joueur de reprendre ponctuellement le contrôle
- N7-30 Flottes constituées à terme de navires et capitaines autonomes
- N7-31 Commandement distant respectant la circulation réelle des informations
- N7-32 Interface expliquant les tâches, affectations et motifs de blocage
- N7-33 Alertes regroupées et limitées aux arbitrages utiles
- N7-34 Efficacité collective issue de l'organisation réelle plutôt que d'un multiplicateur global
- N7-35 Types d'équipages déterminés par leurs activités, contrats et politiques de gestion
- N7-36 Mêmes règles de commandement et d'organisation pour les joueurs et les PNJ
- N7-37 Réutilisation des systèmes de postes, capacités et déplacements existants dans le prototype

## Modalités fonctionnelles et vision

Navire référence propriétaire, armateur, capitaine, second éventuel, membres, compte, cale, postes, ordres et connaissances collectives. Fonction ≠ poste physique ; réutiliser stations, déplacements, collisions, animations et capacités existants. Tâche : origine, objectif, priorité, lieu/poste, compétence, personnel, ressources, durée, état, responsable. Affectation vérifie lieu, poste, compétence, disponibilité, capacité physique, autorité et acceptation ; priorités individuelles 0 interdit, 1 prioritaire, 2 normal, 3 secondaire, 4 occasionnel (proposition). Supervision mobilise un formateur réel. Plusieurs personnes seulement si tâche prévoit coopération, pas d'accélération linéaire automatique. Quarts manuels/automatiques couvrent activités et repos ; signaler trous, réaffecter ou réduire activité. Solo préservé avec arrêt sûr lorsque nécessaire, cap engagé traité selon règles de navigation existantes ; ne pas inventer un pilote automatique illimité.

Ordres directs, tâches, séquences, conditions, objectifs, consignes permanentes. Mandat : émetteur autorisé, bénéficiaire, actifs/domaine, opérations, plafonds cumulés, réservations, durée, révocation, règles de sécurité. Contrôler chaque action, fonds libres et plafond restant, y compris engagements non réglés ; révocation interdit nouvelles décisions et libère seulement réservations annulables, sans effacer contrats valides. Sous-mandats futurs inclus dans parent, jamais extension de droits. Arbitrage : faisabilité et autorité, urgence puis priorité, continuité et id stable ; refus expliqué. Succession opérationnelle capitaine -> second autorisé -> remplaçant désigné -> comportement sûr ; pas de transfert de propriété. Modes combinables par domaine, reprise de contrôle à frontière interruptible. UI tâches, quarts, priorités, ordres, budgets, alertes regroupées. Flottes, cascade complexe, combat et ordres distants reportés.


## Limites
Aucun test exécuté ; les paramètres proposés restent à calibrer. La présentation de chat intégrale n'a pas été retrouvée. Les règles et arbitrages du référentiel/spec priment.
