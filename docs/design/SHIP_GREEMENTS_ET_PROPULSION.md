# Gréements, propulsion et manœuvres — v0.19

Statut : conception déléguée sous validation globale, non livrée.

Réutiliser polaires v0.16 ; coque, voilure, état, charge et personnel modulent une seule fonction de déplacement. Cap souhaité, orientation, vitesse relative et trajectoire distincts. Manœuvre temporelle nécessitant postes et accès, automatisable selon compétences. Gréements interchangeables seulement si structure et emplacements compatibles ; variantes simples de voiles, aucune propulsion motorisée requise. Vent/météo restent déterministes ; pas de double malus météo. Mouillage/amarrage réutilisent règles existantes.

## Arbitrage
Polaires simples paramétrables, manœuvres auto assistées et directes ; pas de simulation hydrodynamique fine, courants/marées/profondeur avancée reportés. Aucun modèle supérieur pour tous angles.

## Recette
Même configuration et vent donnent même déplacement ; manœuvre interrompue garde état ; voile absente ne contribue pas ; vent défavorable entraîne route alternative ; vitesse indépendante du FPS.

[Atelier détaillé](../workshops/v0.19/02-greements-et-propulsion.md) · [Spécification](../specs/V0.19.md).
