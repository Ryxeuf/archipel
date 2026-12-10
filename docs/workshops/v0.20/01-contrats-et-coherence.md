# v0.20 — Atelier 01 : Cohérence globale et contrats métier

10 décembre 2026. Nouvelle présentation sous validation globale explicite de la poursuite et des recommandations ; détails délégués, non validés individuellement. Aucun test de moteur exécuté. [Programme](../../specs/V0.20_DESIGN_PLAN.md).

## Situation et intention
Le prototype doit relier économie, personnages, navires, institutions et missions sans multiplier les sources de vérité. Exemple : un chantier commande 40 bois, un transporteur les livre, les ouvriers fabriquent des planches, puis le navire est construit. Chaque effet doit apparaître une seule fois dans tous les domaines.

## Mécanismes et principes identifiés
- V20-01-01 Inventorier le commit réel, les fonctionnalités livrées, les tests et les lacunes ; distinguer historique, cible, partiellement réalisé, reçu, reporté.
- V20-01-02 Un domaine possède l'état canonique de chaque fait ; autres domaines utilisent références et projections dérivées.
- V20-01-03 Commande = intention, validation de préconditions, résultat accepté/refusé ; événement = fait immuable effectivement produit, daté, causal, versionné.
- V20-01-04 Une transaction métier atomique peut affecter plusieurs domaines ; aucun effet partiel non prévu.
- V20-01-05 Identités stables et références vérifiées ; une réservation n'est ni consommation ni transfert.
- V20-01-06 Les politiques et règles historiques portent leur version.
- V20-01-07 Les migrations résolvent explicitement les contradictions héritées ; ne pas cumuler ancien et nouveau mécanisme.
- V20-01-08 Les vues joueur et LAB n'écrivent jamais l'état à la lecture.
- V20-01-09 Définir les frontières du moteur, des adaptateurs et du rendu sans figer les frameworks.

## Laboratoires reproductibles à implémenter
A — chaîne 40 bois -> transport 40 -> remise 40 -> recette 2 bois/planche ->20 planches : quantités par lot, garde, temps, intrants et sorties explicites. Injecter reprise après remise, le stock ne devient jamais 80.

B — commande C1 sur version 7, C2 sur même version : l'ordre canonique attribue un résultat, l'autre est revalidée ou refusée ; rejouer C1 identique retourne résultat original.

C — ouvrir trois inspecteurs, changer skin et cadence de rendu : hash métier inchangé.

D — tableau de couverture par exigence et test : 8 reçues sur 10 ne permet pas de déclarer les 2 restantes reçues.

Variables : modifier uniquement les entrées déclarées, conserver seed/config/version/snapshot, comparer état avant/après, événements et invariants. Les calculs sont pédagogiques, non résultats mesurés. Utiliser un fork, aucune mutation originale.

## Arbitrage et alternatives
Retenir un noyau commun transactionnel avec événements observables et projections, non un moteur par version. Rejeter réécriture totale, double stockage maître et event sourcing intégral imposé ; journal causal et snapshots suffisent si replay démontré.

## Recette
- Chaîne interdomaines sans duplication
- commande invalide sans mutation
- références orphelines détectées
- projection sans mutation
- règle héritée migrée explicitement
- couverture réelle distincte du plan.

## Limites et sources
[Spécification v0.20](../../specs/V0.20.md), [règles](../../GAME_RULES.md), [laboratoire](../../design/WORLD_LABORATORY.md). Les règles reçues v0.14–19 priment ; aucun chantier différé n'est implicitement livré.
