# v0.19 — Atelier 03 : Masse, capacité et stabilité

10 décembre 2026. Nouvelle présentation, rédigée sous validation globale de Rémy (« enchaine sur la suite et valide les propositions selon tes recommendations »). Les choix ci-dessous sont délégués, non validés individuellement ; exemples pédagogiques non exécutés. [Programme initial](../../specs/V0.19_DESIGN_PLAN.md).

## Situation et intention
Un armateur charge du fer, du bois, de l'eau et des équipements lourds ; la cale semble avoir de la place mais le navire approche sa limite.

## Mécanismes et conséquences
Distinguer masse à vide, modules, cargaison, consommables et personnes ; capacité de masse, volume et emplacements séparés. Coque fixe charge admissible, enveloppe et seuils ; stabilité simplifiée par répartition longitudinale/transversale/verticale, centre de masse abstrait et limites configurables. Utiliser unités cohérentes versionnées, ne pas faire passer calcul ludique pour architecture navale réelle. Effets de surcharge sur performance définis une fois ; opérations dangereuses traitées selon règles et protections, chargement incompatible bloqué par préconditions physiques. Dégradation après avarie peut rendre charge excessive sans faire disparaître marchandises.

## Laboratoires à reproduire
A — capacité masse 100, coque/modules 45, vivres/personnes 15, fret 35 : total 95, reste 5. Volume libre 20 ne permet pas masse 10 supplémentaire.

B — deux charges 20 à positions −2 et +2 : moment transversal nul ; déplacer les deux à +2 donne moment 80 unités abstraites, signaler selon seuil de fixture.

C — capacité réduite de 100 à 90 après avarie, charge 95 : surcharge réelle, réévaluation, aucun effacement.

## Arbitrage et alternatives
Modèle hybride masse/volume/équilibre simplifié ; pas de calcul naval réaliste, ballast liquide dynamique, tirant d'eau et chavirement avancés reportés. Aucune pénalité en double avec polaires.

## Principes retenus (V19-03)
- V19-03-01 Distinguer masse à vide, modules, cargaison, consommables et personnes ; capacité de masse, volume et emplacements séparés.
- V19-03-02 Coque fixe charge admissible, enveloppe et seuils ; stabilité simplifiée par répartition longitudinale/transversale/verticale, centre de masse abstrait et limites configurables.
- V19-03-03 Utiliser unités cohérentes versionnées, ne pas faire passer calcul ludique pour architecture navale réelle.
- V19-03-04 Effets de surcharge sur performance définis une fois ; opérations dangereuses traitées selon règles et protections, chargement incompatible bloqué par préconditions physiques.
- V19-03-05 Dégradation après avarie peut rendre charge excessive sans faire disparaître marchandises.

## Scénarios de recette
- Conservation masse/quantités
- surcharge détectée
- répartition modifie diagnostic
- avarie réduit capacité sans supprimer lot
- aucune dérive de rendu.

## Limites
Aucun test de jeu exécuté ; les nombres sont des fixtures, non des barèmes définitifs. Préserver invariants, déterminisme, sauvegarde, parité joueur/PNJ, protections Port-Libre et absence de mortalité définitive. Voir [spécification](../../specs/V0.19.md).
