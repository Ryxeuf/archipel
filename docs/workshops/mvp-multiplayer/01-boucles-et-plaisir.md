# MVP multijoueur — Atelier 01 : Boucles de gameplay et plaisir de jeu

10 décembre 2026. Proposition à valider, non implémentée. Demande : cinq ateliers de recentrage, simplicité, plaisir, profondeur progressive, réutilisation de l'existant. [Cadrage](../../specs/MULTIPLAYER_MVP.md) · [Règles historiques](../../GAME_RULES.md).

## Principes et mécanismes
- MVP-W01-01 Quatre piliers : exploration (îles, routes, ressources, trésors), commerce (opportunités, fret, bénéfices), gestion (recrutement, formation, organisation et amélioration), aventure (missions, rencontres, adversaires PNJ).
- MVP-W01-02 Multijoueur transversal, pas parcours obligatoire.
- MVP-W01-03 Échelles proposées : action utile 2–5 min, expédition 15–30 min, progression majeure sur plusieurs heures.
- MVP-W01-04 Pendant navigation : carte, équipage, pêche, entretien, préparation et changement de cap ; éviter attente passive.
- MVP-W01-05 Tutoriel facultatif contextualisé, aucun métier imposé, automatisation accessible rapidement, récompenses concrètes, activités rejouables.
- MVP-W01-06 Préserver les parcours existants et le retour Port-Libre.
- MVP-W01-07 Ne pas inventer un contenu ou incident pour chaque voyage.

## Laboratoires reproductibles
L1 — parcours fictif 30 min : 0–3 prise en main, 3–7 préparation, 7–12 traversée, 12–17 escale, 17–23 opportunité, 23–30 progression. Tester sans assistance, mesurer temps jusqu'à premier choix et résultat, temps d'attente et erreurs.

L2 — comparer trajet direct 4 min avec carte/gestion facultative et trajet sans interaction ; mesurer préférence, pas récompense automatique.

L3 — trois parcours libres (commerce, exploration, artisanat/aventure), vérifier qu'aucun ne requiert classe ni coopération obligatoire.

Les chiffres sont des hypothèses ou calculs pédagogiques, non mesures du jeu. Comparer sur copies isolées, mêmes graines et entrées, documenter état, commandes et résultats. Aucun test exécuté.

## Arbitrages recommandés
A : tutoriel imposé vs B : objectifs contextuels facultatifs (B) ; A : voyages longs passifs vs B : voyages courts et activités facultatives (B) ; A : catalogue massif vs B : quelques activités rejouables (B).

## Recette
- Premier voyage sans LAB ni aide externe
- carte lisible et retour sûr
- activité possible en traversée
- échec récupérable
- trois parcours libres
- mesurer satisfaction par retours, jamais la déduire du nombre de clics.

## Statut et limites
Aucune validation individuelle, aucun changement de code, version ou sauvegarde. Les conceptions v0.14–20 sont conservées. Les paramètres nouveaux et choix de périmètre restent à confirmer.
