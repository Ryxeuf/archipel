# v0.19 — Atelier 04 : Ponts, espaces, implantation et circulation

10 décembre 2026. Nouvelle présentation, rédigée sous validation globale de Rémy (« enchaine sur la suite et valide les propositions selon tes recommendations »). Les choix ci-dessous sont délégués, non validés individuellement ; exemples pédagogiques non exécutés. [Programme initial](../../specs/V0.19_DESIGN_PLAN.md).

## Situation et intention
Le joueur aménage un pont marchand puis ajoute un atelier ; les marins doivent continuer à atteindre la table des cartes, la réserve et les couchettes.

## Mécanismes et conséquences
Grille locale en coordonnées métier, ponts/espaces persistants, liaisons explicites, empreinte et orientation module indépendantes du sprite. Masques structure, occupation, circulation, accès de station et réservation de transit distincts. Validation placement par limites, compatibilité, chevauchement, accès et graphe de cheminement ; conserver routes essentielles depuis points d'entrée et zones occupées. Plusieurs espaces reliés simples, pas de construction libre en mer si travaux exigent chantier. Personnages et objets restent localisés ; aucune téléportation au déplacement d'un meuble.

## Laboratoires à reproduire
A — grille 8×6, couloir central, module 2×2 ; placer/faire pivoter puis vérifier cellules et chemin station.

B — bloquer unique accès à couchette occupée : refus ou plan de déplacement préalable.

C — deux ponts reliés par escalier capacité 1, deux marins traversent séquentiellement ; temps selon tâche, présence unique.

## Arbitrage et alternatives
Grille modulaire avec rotation discrète et éditeur assisté ; plusieurs espaces/ponts simples si coque le prévoit. Rejeter placement libre au pixel et collisions déduites des PNG ; édition en chantier par tâches réelles.

## Principes retenus (V19-04)
- V19-04-01 Grille locale en coordonnées métier, ponts/espaces persistants, liaisons explicites, empreinte et orientation module indépendantes du sprite.
- V19-04-02 Masques structure, occupation, circulation, accès de station et réservation de transit distincts.
- V19-04-03 Validation placement par limites, compatibilité, chevauchement, accès et graphe de cheminement ; conserver routes essentielles depuis points d'entrée et zones occupées.
- V19-04-04 Plusieurs espaces reliés simples, pas de construction libre en mer si travaux exigent chantier.
- V19-04-05 Personnages et objets restent localisés ; aucune téléportation au déplacement d'un meuble.

## Scénarios de recette
- Chevauchement refusé
- station inaccessible non utilisable
- chemin de secours protégé
- rotation conserve ID
- changement de pont réel
- anciens sprites compatibles.

## Limites
Aucun test de jeu exécuté ; les nombres sont des fixtures, non des barèmes définitifs. Préserver invariants, déterminisme, sauvegarde, parité joueur/PNJ, protections Port-Libre et absence de mortalité définitive. Voir [spécification](../../specs/V0.19.md).
