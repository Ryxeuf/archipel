# Identité persistante, architecture et coques — v0.19

Statut : conception déléguée sous validation globale, non livrée.

Navire = identité stable + coque + espaces + composants + instances de modules + inventaire + organisation + état maritime. Plan de construction et navire distincts ; type de coque définit contraintes, pas une classe. Propriétaire, armateur, capitaine et gardien distincts. Dimensions en unités métier indépendantes des pixels. Conserver identités et historiques lors des changements admissibles ; changement de coque historique v0.12 migré explicitement. Les transformations structurelles sont des travaux, non un changement instantané d'apparence.

## Arbitrage
Architecture par composition plutôt que classes fermées ; petit catalogue de coques, aucune supériorité universelle ; dimensions abstraites cohérentes et plans versionnés. Rejeter amélioration linéaire et changement de navire par simple skin.

## Recette
Identité stable après renommage ; coque incompatible refusée ; migration des trois profils sans perte ; navire non armé viable ; titre et contrôle distincts.

[Atelier détaillé](../workshops/v0.19/01-architecture-et-coques.md) · [Spécification](../specs/V0.19.md).
