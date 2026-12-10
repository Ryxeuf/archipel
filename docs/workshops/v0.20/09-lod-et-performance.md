# v0.20 — Atelier 09 : Niveaux de simulation et performances

10 décembre 2026. Nouvelle présentation sous validation globale explicite de la poursuite et des recommandations ; détails délégués, non validés individuellement. Aucun test de moteur exécuté. [Programme](../../specs/V0.20_DESIGN_PLAN.md).

## Situation et intention
Le monde s'étend au-delà de l'écran du joueur. Un navire marchand éloigné doit effectuer ses engagements même si aucun personnage n'observe sa route.

## Mécanismes et principes identifiés
- V20-09-01 Distinguer précision du modèle, cadence métier et cadence d'affichage.
- V20-09-02 Simulation détaillée pour activités nécessitant positions et interactions fines ; agrégation pour activités compatibles, déclenchée par activité/contraintes, pas seule proximité du joueur.
- V20-09-03 Contrat de promotion/rétrogradation : ID, temps, biens, garde, réservations, contrats, RNG, événements et connaissances conservés, aucune double matérialisation.
- V20-09-04 Interdire agrégation si événement critique non représentable ; découper au prochain événement ou simuler détail.
- V20-09-05 Définir équivalence stricte entre modes continu/segmenté/reprise/rendu à même modèle ; entre niveaux de détail distincts, comparer invariants et effets essentiels, écarts explicités et approuvés.
- V20-09-06 Profiling par phase et domaine ; p50/p95/p99/max, débit logique, mémoire, taille sauvegarde, croissance événements/graphes, coût transitions.
- V20-09-07 Pas de suppression de preuve ou dette pour gagner mémoire.
- V20-09-08 Budgets par cible mesurés avant recette, seuils fixés sur référence et charge déclarée ; ne pas confondre PC de développement et matériel serveur.

## Laboratoires reproductibles à implémenter
A — trois régions, deux actives par activités réelles ; passer un navire en détail avant rencontre, comparer garde/contrat/temps avant-après.

B — 1000 événements fictifs, coût phase A 60%, B 30%, C 10% : optimiser A seulement après profil réel.

C — exécuter même trace en continu et par morceaux de 24h, comparer hash canonique.

D — croissance de graphe par 1/30/90/365j, vérifier archives et références actives.

Variables : modifier uniquement les entrées déclarées, conserver seed/config/version/snapshot, comparer état avant/après, événements et invariants. Les calculs sont pédagogiques, non résultats mesurés. Utiliser un fork, aucune mutation originale.

## Arbitrage et alternatives
Retenir simulation événementielle hybride avec transitions contrôlées ; rejeter gel hors écran, raccourcis économiques et objectif de FPS comme seule mesure. Pas de choix de sharding ou parallélisme distribué avant benchmark.

## Recette
- Aucun acteur dupliqué
- transition conserve droits et biens
- événement critique traité
- replay strict même modèle
- écarts LOD justifiés
- profilage reproductible
- aucune croissance non bornée sans diagnostic.

## Limites et sources
[Spécification v0.20](../../specs/V0.20.md), [règles](../../GAME_RULES.md), [laboratoire](../../design/WORLD_LABORATORY.md). Les règles reçues v0.14–19 priment ; aucun chantier différé n'est implicitement livré.
