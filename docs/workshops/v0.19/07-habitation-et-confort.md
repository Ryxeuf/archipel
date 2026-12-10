# v0.19 — Atelier 07 : Habitation, couchettes, confort et quarts

10 décembre 2026. Nouvelle présentation, rédigée sous validation globale de Rémy (« enchaine sur la suite et valide les propositions selon tes recommendations »). Les choix ci-dessous sont délégués, non validés individuellement ; exemples pédagogiques non exécutés. [Programme initial](../../specs/V0.19_DESIGN_PLAN.md).

## Situation et intention
Un navire de six marins possède quatre couchettes et un espace commun ; une expédition longue rend le repos important.

## Mécanismes et conséquences
Réutiliser besoins/fatigue/santé v0.15. Couchette = place et créneau, capacité et accessibilité ; partage par quarts compatibles, pas sommeil simultané fictif. Confort contextualisé (espace, état, bruit/activité, repos, conditions) et effets via récupération/morale existantes, pas bonus global. Espaces communs, réserve de vivres, soins simples et lieux de repos ; pas de décoration donnant directement compétence. Automatiser routine, possibilité d'aménagement personnel. Sous-effectif et sureffectif ont conséquences concrètes ; incapacité temporaire, aucune mortalité définitive.

## Laboratoires à reproduire
A — 6 marins, 4 couchettes, 2 quarts de sommeil non chevauchants : planning possible si tâches compatibles ; 6 dorment simultanément impossible.

B — formule proposée v0.15 confort 50, sommeil −3,5 fatigue/h ; 8h -> −28, pas nouveau malus.

C — 6 personnes ×2j =12 rations à 1/j si règle reçue, pas de double consommation.

## Arbitrage et alternatives
Habitation fonctionnelle et confort simplifié ; hygiène/eau/nutrition/maladies avancées restent chantiers séparés. Aucun mobilier magique ni micromanagement obligatoire.

## Principes retenus (V19-07)
- V19-07-01 Réutiliser besoins/fatigue/santé v0.15.
- V19-07-02 Couchette = place et créneau, capacité et accessibilité ; partage par quarts compatibles, pas sommeil simultané fictif.
- V19-07-03 Confort contextualisé (espace, état, bruit/activité, repos, conditions) et effets via récupération/morale existantes, pas bonus global.
- V19-07-04 Espaces communs, réserve de vivres, soins simples et lieux de repos ; pas de décoration donnant directement compétence.
- V19-07-05 Automatiser routine, possibilité d'aménagement personnel.
- V19-07-06 Sous-effectif et sureffectif ont conséquences concrètes ; incapacité temporaire, aucune mortalité définitive.

## Scénarios de recette
- Sommeil réellement affecté
- partage sans double occupation
- repos inaccessible bloqué
- besoins et fatigue non dupliqués
- confort sans compétence gratuite.

## Limites
Aucun test de jeu exécuté ; les nombres sont des fixtures, non des barèmes définitifs. Préserver invariants, déterminisme, sauvegarde, parité joueur/PNJ, protections Port-Libre et absence de mortalité définitive. Voir [spécification](../../specs/V0.19.md).
