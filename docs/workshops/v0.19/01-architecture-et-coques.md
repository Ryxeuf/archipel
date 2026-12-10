# v0.19 — Atelier 01 : Identité persistante, architecture et coques

10 décembre 2026. Nouvelle présentation, rédigée sous validation globale de Rémy (« enchaine sur la suite et valide les propositions selon tes recommendations »). Les choix ci-dessous sont délégués, non validés individuellement ; exemples pédagogiques non exécutés. [Programme initial](../../specs/V0.19_DESIGN_PLAN.md).

## Situation et intention
Un capitaine possède un navire marchand, souhaite le transformer pour explorer sans perdre son historique, son équipage ou sa cargaison.

## Mécanismes et conséquences
Navire = identité stable + coque + espaces + composants + instances de modules + inventaire + organisation + état maritime. Plan de construction et navire distincts ; type de coque définit contraintes, pas une classe. Propriétaire, armateur, capitaine et gardien distincts. Dimensions en unités métier indépendantes des pixels. Conserver identités et historiques lors des changements admissibles ; changement de coque historique v0.12 migré explicitement. Les transformations structurelles sont des travaux, non un changement instantané d'apparence.

## Laboratoires à reproduire
A — coque standard 65 unités, transport 80 et vitesse relative .92, fine 60 et 1.12 : profils historiques à préserver en migration, pas des valeurs d'équilibre définitives. Comparer à vide/chargé, avec espaces et postes disponibles.

B — un module de 4 cases doit entrer dans une zone de 6 cases compatibles ; s'il y a 3 cases libres, montage impossible.

C — changement de propriétaire : comparer ID, histoire, biens tiers et contrats avant/après.

## Arbitrage et alternatives
Architecture par composition plutôt que classes fermées ; petit catalogue de coques, aucune supériorité universelle ; dimensions abstraites cohérentes et plans versionnés. Rejeter amélioration linéaire et changement de navire par simple skin.

## Principes retenus (V19-01)
- V19-01-01 Navire = identité stable + coque + espaces + composants + instances de modules + inventaire + organisation + état maritime.
- V19-01-02 Plan de construction et navire distincts ; type de coque définit contraintes, pas une classe.
- V19-01-03 Propriétaire, armateur, capitaine et gardien distincts.
- V19-01-04 Dimensions en unités métier indépendantes des pixels.
- V19-01-05 Conserver identités et historiques lors des changements admissibles ; changement de coque historique v0.12 migré explicitement.
- V19-01-06 Les transformations structurelles sont des travaux, non un changement instantané d'apparence.

## Scénarios de recette
- Identité stable après renommage
- coque incompatible refusée
- migration des trois profils sans perte
- navire non armé viable
- titre et contrôle distincts.

## Limites
Aucun test de jeu exécuté ; les nombres sont des fixtures, non des barèmes définitifs. Préserver invariants, déterminisme, sauvegarde, parité joueur/PNJ, protections Port-Libre et absence de mortalité définitive. Voir [spécification](../../specs/V0.19.md).
