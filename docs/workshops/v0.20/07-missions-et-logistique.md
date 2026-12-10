# v0.20 — Atelier 07 : Missions, services et logistique

10 décembre 2026. Nouvelle présentation sous validation globale explicite de la poursuite et des recommandations ; détails délégués, non validés individuellement. Aucun test de moteur exécuté. [Programme](../../specs/V0.20_DESIGN_PLAN.md).

## Situation et intention
Une pénurie déclenche une commission financée ; un PNJ la résout avant le joueur. Une deuxième demande reste sans financement et une exploration libre ne trouve aucun acheteur.

## Mécanismes et principes identifiés
- V20-07-01 Besoin réel/perçu, objectif, offre, candidature, contrat, activité, résultat, attribution et règlement restent distincts.
- V20-07-02 Vérifier causalité, versions, financement réel, concurrence, réservations, effort/résultat, partiels et droits acquis.
- V20-07-03 Toute prestation consomme les moyens requis ; une escorte peut réussir sans attaque et une recherche sans découverte selon clause.
- V20-07-04 Transport pour tiers : propriété/garde, lots, capacité par segment, manutention et provenance.
- V20-07-05 Courrier : message/version/tentative/réception/lecture distincts, relais physiques, traitement unique, correction différée.
- V20-07-06 Économie de l'information : support, contenu, licence et connaissance séparés.
- V20-07-07 Mesurer besoins non satisfaits, couverture, coûts, délais, défauts et résultats, sans quota.
- V20-07-08 Tester disparition du besoin, interruption, insolvabilité et absence joueur ; ne pas créer de cible à acceptation.

## Laboratoires reproductibles à implémenter
A — 40 bois, deux tranches de 20 à 210 PO : paiement 100 sur première tranche, droit restant 110 ; retrait offre n'annule pas contrat.

B — capacité 50, deux réservations de 40 même segment : une seule compatible ; fractionner livraison sans dupliquer lots.

C — message M/v1, T2 reçue J5 puis T1 J7 : deux remises physiques, un traitement métier.

D — 100 besoins, 55 résolus sans commission, 25 avec, 20 non résolus : répartition illustrative, non cible.

Variables : modifier uniquement les entrées déclarées, conserver seed/config/version/snapshot, comparer état avant/après, événements et invariants. Les calculs sont pédagogiques, non résultats mesurés. Utiliser un fork, aucune mutation originale.

## Arbitrage et alternatives
Retenir moteur commun, missions émergentes sans catalogue rempli artificiellement, contrats financés et logistique réelle. Rejeter réinitialisation d'offres, paiements gratuits et courrier distant instantané.

## Recette
- Concurrence atomique
- besoin sans fonds persistant
- contrat après expiration offre
- aucun double paiement
- garde et provenance conservées
- relance idempotente
- exploration libre sans acheteur.

## Limites et sources
[Spécification v0.20](../../specs/V0.20.md), [règles](../../GAME_RULES.md), [laboratoire](../../design/WORLD_LABORATORY.md). Les règles reçues v0.14–19 priment ; aucun chantier différé n'est implicitement livré.
