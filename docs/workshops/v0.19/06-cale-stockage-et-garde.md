# v0.19 — Atelier 06 : Cale, stockage, chargement et garde

10 décembre 2026. Nouvelle présentation, rédigée sous validation globale de Rémy (« enchaine sur la suite et valide les propositions selon tes recommendations »). Les choix ci-dessous sont délégués, non validés individuellement ; exemples pédagogiques non exécutés. [Programme initial](../../specs/V0.19_DESIGN_PLAN.md).

## Situation et intention
Deux clients confient du fret au même navire, dont une partie doit être déposée à une escale intermédiaire.

## Mécanismes et conséquences
Cales et espaces de stockage ont capacité masse/volume/emplacement, compatibilités et accès. Lot garde propriétaire, provenance et revendications ; rangement interne ne transfère pas titre. Réservation segment/période v0.18, revalidation à chargement, manutention temporelle avec personnel et accès. Vivres et pièces occupent capacité réelle ; quantités disponibles/réservées/embarquées/livrées distinctes. Dépôt et transfert de garde réels. Personnes ont places d'accueil distinctes du fret, besoins et consentement/autorisation ; passagers simples seulement si capacité et droits, réseau passager avancé reporté.

## Laboratoires à reproduire
A — cale 50, consommables 10, fret A 30 : reste 10 ; fret B 20 refusé sur même segment, possible après remise A.

B — 40 lots chargés, 20 livrés, 5 perdus par événement : 15 à bord, 20 destination, 5 perte enregistrée.

C — 2 places d'accueil et 3 personnes : coordonner alternative, aucune personne traitée comme marchandise.

## Arbitrage et alternatives
Stockage multi-zones simple, capacité et garde communes ; pas d'inventaire personnel infini ni optimisation de conteneurs avancée. Préserver contrats de fret existants.

## Principes retenus (V19-06)
- V19-06-01 Cales et espaces de stockage ont capacité masse/volume/emplacement, compatibilités et accès.
- V19-06-02 Lot garde propriétaire, provenance et revendications ; rangement interne ne transfère pas titre.
- V19-06-03 Réservation segment/période v0.18, revalidation à chargement, manutention temporelle avec personnel et accès.
- V19-06-04 Vivres et pièces occupent capacité réelle ; quantités disponibles/réservées/embarquées/livrées distinctes.
- V19-06-05 Dépôt et transfert de garde réels.
- V19-06-06 Personnes ont places d'accueil distinctes du fret, besoins et consentement/autorisation ; passagers simples seulement si capacité et droits, réseau passager avancé reporté.

## Scénarios de recette
- Chargement sans transfert de titre
- capacité non doublée
- remise partielle
- accès bloqué
- avarie conserve inventaire
- personne localisée et besoins réels.

## Limites
Aucun test de jeu exécuté ; les nombres sont des fixtures, non des barèmes définitifs. Préserver invariants, déterminisme, sauvegarde, parité joueur/PNJ, protections Port-Libre et absence de mortalité définitive. Voir [spécification](../../specs/V0.19.md).
