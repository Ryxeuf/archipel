# v0.20 — Atelier 08 : Navires et compromis de conception

10 décembre 2026. Nouvelle présentation sous validation globale explicite de la poursuite et des recommandations ; détails délégués, non validés individuellement. Aucun test de moteur exécuté. [Programme](../../specs/V0.20_DESIGN_PLAN.md).

## Situation et intention
Un armateur compare une coque de transport, une coque fine et un atelier flottant sur plusieurs activités, sans présumer que l'un est supérieur partout.

## Mécanismes et principes identifiés
- V20-08-01 Réutiliser plans et instances, masse/volume/encombrement, stabilité abstraite, grilles et accès, stations, postes, couchettes, cale et équipage.
- V20-08-02 Aucun skin n'altère effet métier.
- V20-08-03 Comparer profils sous conditions identiques puis dans leurs domaines de spécialisation, analyser fronts de Pareto (coûts, délais, capacité, autonomie, disponibilité) sans score universel.
- V20-08-04 Une configuration dominée dans une fixture n'est pas nécessairement dominée partout ; si domination persistante sur domaines représentatifs, documenter diagnostic et proposer réglage plutôt que bonus arbitraire.
- V20-08-05 Transformations, dépôts, travaux, qualité et patrimoine réels ; avarie peut réduire capacité sans effacer fret.
- V20-08-06 Vérifier stations et sortie accessibles avant placement ; préserver animation et fallback.

## Laboratoires reproductibles à implémenter
A — standard 65, transport 80/.92, fine 60/1.12 : références historiques, pas nouveau barème. Comparer charge identique et capacité maximale, temps et coûts.

B — masse 95/100, avarie limite 90 : surcharge 5, aucun bien supprimé.

C — cible cale 60, fret 70 : dépôt réel de 10 avant transformation.

D — même plan avec sprite alternatif : hash métier identique ; comparer cheminement et clic.

Variables : modifier uniquement les entrées déclarées, conserver seed/config/version/snapshot, comparer état avant/après, événements et invariants. Les calculs sont pédagogiques, non résultats mesurés. Utiliser un fork, aucune mutation originale.

## Arbitrage et alternatives
Retenir optimisation multicritère et spécialisation libre, rejeter classes, progression linéaire et égalisation forcée des performances. Les coefficients navals sont à mesurer avant réception.

## Recette
- Aucune superposition invalide
- accès et tâches réels
- masse et lots conservés
- transformation sans reset
- skin sans effet
- fallback animé
- comparaison multicritère documentée.

## Limites et sources
[Spécification v0.20](../../specs/V0.20.md), [règles](../../GAME_RULES.md), [laboratoire](../../design/WORLD_LABORATORY.md). Les règles reçues v0.14–19 priment ; aucun chantier différé n'est implicitement livré.
