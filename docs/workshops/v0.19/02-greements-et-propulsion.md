# v0.19 — Atelier 02 : Gréements, propulsion et manœuvres

10 décembre 2026. Nouvelle présentation, rédigée sous validation globale de Rémy (« enchaine sur la suite et valide les propositions selon tes recommendations »). Les choix ci-dessous sont délégués, non validés individuellement ; exemples pédagogiques non exécutés. [Programme initial](../../specs/V0.19_DESIGN_PLAN.md).

## Situation et intention
Un navire d'exploration léger doit rejoindre un port face au vent, tandis qu'un transporteur chargé suit une autre route.

## Mécanismes et conséquences
Réutiliser polaires v0.16 ; coque, voilure, état, charge et personnel modulent une seule fonction de déplacement. Cap souhaité, orientation, vitesse relative et trajectoire distincts. Manœuvre temporelle nécessitant postes et accès, automatisable selon compétences. Gréements interchangeables seulement si structure et emplacements compatibles ; variantes simples de voiles, aucune propulsion motorisée requise. Vent/météo restent déterministes ; pas de double malus météo. Mouillage/amarrage réutilisent règles existantes.

## Laboratoires à reproduire
A — route 300 unités à 60 u/h =5h, détour 360 à 90=4h ; comparer temps et vivres.

B — deux profils polaires fictifs : près du vent 40/55, vent favorable 85/75 u/h ; changer angle, état voilure, charge et équipage ; aucune courbe validée.

C — manœuvre exige deux agents, un seul disponible : attente ou alternative compatible, pas bonus gratuit.

## Arbitrage et alternatives
Polaires simples paramétrables, manœuvres auto assistées et directes ; pas de simulation hydrodynamique fine, courants/marées/profondeur avancée reportés. Aucun modèle supérieur pour tous angles.

## Principes retenus (V19-02)
- V19-02-01 Réutiliser polaires v0.16 ; coque, voilure, état, charge et personnel modulent une seule fonction de déplacement.
- V19-02-02 Cap souhaité, orientation, vitesse relative et trajectoire distincts.
- V19-02-03 Manœuvre temporelle nécessitant postes et accès, automatisable selon compétences.
- V19-02-04 Gréements interchangeables seulement si structure et emplacements compatibles ; variantes simples de voiles, aucune propulsion motorisée requise.
- V19-02-05 Vent/météo restent déterministes ; pas de double malus météo.
- V19-02-06 Mouillage/amarrage réutilisent règles existantes.

## Scénarios de recette
- Même configuration et vent donnent même déplacement
- manœuvre interrompue garde état
- voile absente ne contribue pas
- vent défavorable entraîne route alternative
- vitesse indépendante du FPS.

## Limites
Aucun test de jeu exécuté ; les nombres sont des fixtures, non des barèmes définitifs. Préserver invariants, déterminisme, sauvegarde, parité joueur/PNJ, protections Port-Libre et absence de mortalité définitive. Voir [spécification](../../specs/V0.19.md).
