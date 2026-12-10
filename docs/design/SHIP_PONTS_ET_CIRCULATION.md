# Ponts, espaces, implantation et circulation — v0.19

Statut : conception déléguée sous validation globale, non livrée.

Grille locale en coordonnées métier, ponts/espaces persistants, liaisons explicites, empreinte et orientation module indépendantes du sprite. Masques structure, occupation, circulation, accès de station et réservation de transit distincts. Validation placement par limites, compatibilité, chevauchement, accès et graphe de cheminement ; conserver routes essentielles depuis points d'entrée et zones occupées. Plusieurs espaces reliés simples, pas de construction libre en mer si travaux exigent chantier. Personnages et objets restent localisés ; aucune téléportation au déplacement d'un meuble.

## Arbitrage
Grille modulaire avec rotation discrète et éditeur assisté ; plusieurs espaces/ponts simples si coque le prévoit. Rejeter placement libre au pixel et collisions déduites des PNG ; édition en chantier par tâches réelles.

## Recette
Chevauchement refusé ; station inaccessible non utilisable ; chemin de secours protégé ; rotation conserve ID ; changement de pont réel ; anciens sprites compatibles.

[Atelier détaillé](../workshops/v0.19/04-ponts-et-circulation.md) · [Spécification](../specs/V0.19.md).
