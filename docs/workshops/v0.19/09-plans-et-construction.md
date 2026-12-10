# v0.19 — Atelier 09 : Plans, recettes, chantiers et construction

10 décembre 2026. Nouvelle présentation, rédigée sous validation globale de Rémy (« enchaine sur la suite et valide les propositions selon tes recommendations »). Les choix ci-dessous sont délégués, non validés individuellement ; exemples pédagogiques non exécutés. [Programme initial](../../specs/V0.19_DESIGN_PLAN.md).

## Situation et intention
Un marchand commande une coque et des aménagements à un chantier ; un fournisseur indépendant doit livrer les pièces.

## Mécanismes et conséquences
Plan versionné définit coque, composants, interfaces, espaces et contraintes ; exemplaire construit distinct du plan. Validation statique avant contrat, coûts estimés puis réels. Commande financée, chantier avec capacité, personnel, postes, matières et temps ; étapes réservées, consommation explicite et progrès persistant. Réutiliser recettes v0.14 et contrats v0.18 ; sous-traitance possible, aucune création de pièces à signature. Qualité par matière/travail/conditions selon règles reçues, pas rareté arbitraire. Livraison/réception et transfert de titre selon accord, mise en service après prérequis. Plans reproductibles et exportables comme données, pas exécution de code.

## Laboratoires à reproduire
A — recette historique 2 bois/planche, 2 fer/ferrure ; commande 10 planches et 5 ferrures ->20 bois/10 fer, temps et postes selon catalogue reçu.

B — budget 800, acompte 200, étapes 300/300 ; vérifier réserve/droits/solde.

C — chantier un emplacement, deux commandes incompatibles ; seconde en attente ; interruption conserve pièces et avancement.

## Arbitrage et alternatives
Catalogue de plans et éditeur modulaire simple ; construction progressive avec chantiers réels. Rejeter génération instantanée, plans exécutables arbitraires et qualité par couleur.

## Principes retenus (V19-09)
- V19-09-01 Plan versionné définit coque, composants, interfaces, espaces et contraintes ; exemplaire construit distinct du plan.
- V19-09-02 Validation statique avant contrat, coûts estimés puis réels.
- V19-09-03 Commande financée, chantier avec capacité, personnel, postes, matières et temps ; étapes réservées, consommation explicite et progrès persistant.
- V19-09-04 Réutiliser recettes v0.14 et contrats v0.18 ; sous-traitance possible, aucune création de pièces à signature.
- V19-09-05 Qualité par matière/travail/conditions selon règles reçues, pas rareté arbitraire.
- V19-09-06 Livraison/réception et transfert de titre selon accord, mise en service après prérequis.
- V19-09-07 Plans reproductibles et exportables comme données, pas exécution de code.

## Scénarios de recette
- Plan incompatible non accepté
- manque de matériaux bloque
- commandes concurrentes sans double station
- reprise sans double consommation
- réception et titre distincts.

## Limites
Aucun test de jeu exécuté ; les nombres sont des fixtures, non des barèmes définitifs. Préserver invariants, déterminisme, sauvegarde, parité joueur/PNJ, protections Port-Libre et absence de mortalité définitive. Voir [spécification](../../specs/V0.19.md).
