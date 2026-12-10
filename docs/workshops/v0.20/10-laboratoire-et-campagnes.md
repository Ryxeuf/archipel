# v0.20 — Atelier 10 : Laboratoire, administration et campagnes

10 décembre 2026. Nouvelle présentation sous validation globale explicite de la poursuite et des recommandations ; détails délégués, non validés individuellement. Aucun test de moteur exécuté. [Programme](../../specs/V0.20_DESIGN_PLAN.md).

## Situation et intention
Un concepteur observe un monde autonome, isole une perturbation, compare deux politiques et retrouve le premier événement divergent sans toucher à la partie originale.

## Mécanismes et principes identifiés
- V20-10-01 Finaliser LAB-00 à LAB-08 ; LAB-09 reste phase serveur.
- V20-10-02 Joueur filtré, observateur lecture seule, expérience sur fork par défaut, administration autorisée et auditée.
- V20-10-03 Inspecteurs de chaque domaine, carte réelle/connue, recherche par ID, chronologie causale, suivi d'entité, état brut et projections, contraintes, décisions, échéances et réservations.
- V20-10-04 Contrôle du temps global solo/LAB : pause, pas, avance bornée, prochain événement, point d'arrêt sur invariant, annulation à frontière sûre.
- V20-10-05 Catalogue de commandes typées disponibles seulement si mécanisme livré ; injection naturelle distincte de correction admin, source/puits explicite.
- V20-10-06 Configuration versionnée, snapshots et seeds, export JSON/CSV et manifestes de campagne, comparaison A/B et interversion avec migration explicite.
- V20-10-07 Harness sans rendu, assertions indépendantes, tests négatifs et régression ; arrêt et diagnostic au premier invariant violé, conserver traces.
- V20-10-08 Mesures et seuils distincts des invariants ; aucune simulation présentée comme réelle si non exécutée.

## Laboratoires reproductibles à implémenter
A — 18 profils × 3 graines × 4 horizons =216 exécutions, 26244 jours logiques hors variantes ; 1825 exploratoire sur 3 profils ×3 graines =9 exécutions, 16425 jours.

B — fork S0, rupture de liaison J10, original inchangé ; comparer flux, besoins et dettes.

C — introduire violation comptable uniquement dans fixture invalide et vérifier arrêt, ID et causalité ; pas de corruption de partie.

D — comparaison deux configs avec mêmes seeds, quantiles et écarts, ne pas sélectionner uniquement résultats favorables.

Variables : modifier uniquement les entrées déclarées, conserver seed/config/version/snapshot, comparer état avant/après, événements et invariants. Les calculs sont pédagogiques, non résultats mesurés. Utiliser un fork, aucune mutation originale.

## Arbitrage et alternatives
Retenir laboratoire unique, campagnes reproductibles et audit ; rejeter second moteur, interventions invisibles, benchmarks inventés et accès admin depuis mode joueur.

## Recette
- Lecture sans mutation
- fork original intact
- commande admin refusée au joueur
- avance bornée
- violation détectée
- export reproductible
- comparaison multi-graines
- rapport réel avant réception.

## Limites et sources
[Spécification v0.20](../../specs/V0.20.md), [règles](../../GAME_RULES.md), [laboratoire](../../design/WORLD_LABORATORY.md). Les règles reçues v0.14–19 priment ; aucun chantier différé n'est implicitement livré.
