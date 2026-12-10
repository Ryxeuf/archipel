# Masse, capacité et stabilité — v0.19

Statut : conception déléguée sous validation globale, non livrée.

Distinguer masse à vide, modules, cargaison, consommables et personnes ; capacité de masse, volume et emplacements séparés. Coque fixe charge admissible, enveloppe et seuils ; stabilité simplifiée par répartition longitudinale/transversale/verticale, centre de masse abstrait et limites configurables. Utiliser unités cohérentes versionnées, ne pas faire passer calcul ludique pour architecture navale réelle. Effets de surcharge sur performance définis une fois ; opérations dangereuses traitées selon règles et protections, chargement incompatible bloqué par préconditions physiques. Dégradation après avarie peut rendre charge excessive sans faire disparaître marchandises.

## Arbitrage
Modèle hybride masse/volume/équilibre simplifié ; pas de calcul naval réaliste, ballast liquide dynamique, tirant d'eau et chavirement avancés reportés. Aucune pénalité en double avec polaires.

## Recette
Conservation masse/quantités ; surcharge détectée ; répartition modifie diagnostic ; avarie réduit capacité sans supprimer lot ; aucune dérive de rendu.

[Atelier détaillé](../workshops/v0.19/03-masse-et-stabilite.md) · [Spécification](../specs/V0.19.md).
