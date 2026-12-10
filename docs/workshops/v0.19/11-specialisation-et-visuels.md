# v0.19 — Atelier 11 : Spécialisation, personnalisation visuelle et pipeline graphique

10 décembre 2026. Nouvelle présentation, rédigée sous validation globale de Rémy (« enchaine sur la suite et valide les propositions selon tes recommendations »). Les choix ci-dessous sont délégués, non validés individuellement ; exemples pédagogiques non exécutés. [Programme initial](../../specs/V0.19_DESIGN_PLAN.md).

## Situation et intention
Deux navires de même coque sont aménagés l'un pour commerce, l'autre pour exploration ; le joueur veut modifier leur nom, couleurs et apparence.

## Mécanismes et conséquences
Spécialisation découle des capacités, espaces, équipements, charge, équipage et politiques ; aucun rôle verrouillé ni bonus de classe. Préréglages facultatifs sont des plans valides modifiables. Apparence (nom, pavillon, couleurs, matériaux visuels, décor) distincte de droits, reconnaissance et effet métier ; pavillon déclaré ne confère pas affiliation. Pipeline G0–G4 : sources conservées, manifeste et ancrages, empreinte/collision métier indépendante, profondeur, animations et fallback historique ; pas d'assets statiques remplaçant marche animée. Variantes visuelles sans modification de règles, offline et mobile. Décor physique occupant une case doit le déclarer dans modèle métier, skin pur non.

## Laboratoires à reproduire
A — comparer profils commerce (capacité), exploration (autonomie), atelier (production), protection (disponibilité) avec mêmes moyens, aucun score universel.

B — même empreinte et station, deux sprites différents : hash métier identique.

C — asset manquant : fallback, clic et cheminement inchangés.

## Arbitrage et alternatives
Préréglages et éditeur modulaire, couleurs et noms simples, identité graphique découplée ; calques avancés et génération massive ultérieurs. Rejeter rareté cosmétique donnant puissance.

## Principes retenus (V19-11)
- V19-11-01 Spécialisation découle des capacités, espaces, équipements, charge, équipage et politiques ; aucun rôle verrouillé ni bonus de classe.
- V19-11-02 Préréglages facultatifs sont des plans valides modifiables.
- V19-11-03 Apparence (nom, pavillon, couleurs, matériaux visuels, décor) distincte de droits, reconnaissance et effet métier ; pavillon déclaré ne confère pas affiliation.
- V19-11-04 Pipeline G0–G4 : sources conservées, manifeste et ancrages, empreinte/collision métier indépendante, profondeur, animations et fallback historique ; pas d'assets statiques remplaçant marche animée.
- V19-11-05 Variantes visuelles sans modification de règles, offline et mobile.
- V19-11-06 Décor physique occupant une case doit le déclarer dans modèle métier, skin pur non.

## Scénarios de recette
- Skin ne change aucune capacité
- pavillon non autorisation
- fallback préserve animation
- tests ancrage/profondeur/clic
- export/import plan sans asset externe.

## Limites
Aucun test de jeu exécuté ; les nombres sont des fixtures, non des barèmes définitifs. Préserver invariants, déterminisme, sauvegarde, parité joueur/PNJ, protections Port-Libre et absence de mortalité définitive. Voir [spécification](../../specs/V0.19.md).
