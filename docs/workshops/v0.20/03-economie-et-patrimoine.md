# v0.20 — Atelier 03 : Équilibrage économique et patrimonial

10 décembre 2026. Nouvelle présentation sous validation globale explicite de la poursuite et des recommandations ; détails délégués, non validés individuellement. Aucun test de moteur exécuté. [Programme](../../specs/V0.20_DESIGN_PLAN.md).

## Situation et intention
Trois ports interdépendants subissent une interruption d'approvisionnement ; des commerçants trouvent des alternatives tandis que certains établissements restent en difficulté.

## Mécanismes et principes identifiés
- V20-03-01 Rapprochement comptable par opération et périmètre : stock final = initial + entrées − sorties + sources − puits ; distinguer transformation, transfert interne, perte et consommation.
- V20-03-02 Monnaie physique et créances séparées, réservations incluses dans total, aucun revenu avant encaissement.
- V20-03-03 Population agrégée et individualisée sans duplication, emploi et temps réels.
- V20-03-04 Mesurer prix, volumes, stocks, couverture vitale, revenus, dépenses, dettes, marges, concentration, ruptures et reprise ; aucun prix ou taux de profit forcé.
- V20-03-05 Évaluer causalement pénurie, rupture de route, fiscalité, faillite et nouvelle production ; stabilité ne signifie pas absence de crise.
- V20-03-06 Fixer fixtures avec sources et puits explicites, région bornée et plusieurs graines.
- V20-03-07 Port-Libre : garanties explicites de reprise, moyens comptabilisés ; pas de subvention cachée.
- V20-03-08 Paramètres versionnés, balayages sur forks, choix justifiés par rapports ; ne jamais corriger l'état silencieusement pour atteindre cible.

## Laboratoires reproductibles à implémenter
A — stock 100 +30 reçus −20 consommés −10 transférés =100 ; transfert interne au périmètre global s'annule.

B — fonds 600, réserve 200, paiement 100 sur réserve : fonds 500, réserve 100, libre 400 ; créance non encaissée séparée.

C — demande 100/j, flux 60, réserve 200 : 5 jours de couverture sous hypothèse constante ; couper puis restaurer flux et mesurer reprise réelle.

D — comparer trois graines et prix/salaires/réapprovisionnement, rapport quantiles et causes, pas de seuil universel.

Variables : modifier uniquement les entrées déclarées, conserver seed/config/version/snapshot, comparer état avant/après, événements et invariants. Les calculs sont pédagogiques, non résultats mesurés. Utiliser un fork, aucune mutation originale.

## Arbitrage et alternatives
Retenir conservation stricte et stabilité empirique des boucles essentielles ; rejeter stocks renouvelés pour équilibrage, prix imposés et faillite par score. Réglages économiques après mesures.

## Recette
- Conservation par lot et monnaie
- défaut sans création de fonds
- individualisation sans duplication
- crise causale
- reprise avec moyens restaurés
- aucune dépendance à découverte joueur.

## Limites et sources
[Spécification v0.20](../../specs/V0.20.md), [règles](../../GAME_RULES.md), [laboratoire](../../design/WORLD_LABORATORY.md). Les règles reçues v0.14–19 priment ; aucun chantier différé n'est implicitement livré.
