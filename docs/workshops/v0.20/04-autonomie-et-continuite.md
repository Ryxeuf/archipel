# v0.20 — Atelier 04 : Autonomie humaine et continuité du gameplay

10 décembre 2026. Nouvelle présentation sous validation globale explicite de la poursuite et des recommandations ; détails délégués, non validés individuellement. Aucun test de moteur exécuté. [Programme](../../specs/V0.20_DESIGN_PLAN.md).

## Situation et intention
Un équipage manque de vivres et son capitaine est temporairement incapable de travailler. L'organisation doit continuer dans les limites des mandats sans remplacer magiquement le personnage.

## Mécanismes et principes identifiés
- V20-04-01 Réutiliser personnalité, valeurs, aspirations, perception, Utility AI/GOAP/FSM, tâches, fatigue, santé, relations, organisations.
- V20-04-02 Faisabilité distincte d'utilité, connaissance limitée, réévaluation bornée et raisons observables.
- V20-04-03 Prévenir boucles de planification, famine systémique causée par défaut moteur, tâches incompatibles et consommation double.
- V20-04-04 Incapacité temporaire pour tous ; mortalité définitive et succession patrimoniale avancée reportées.
- V20-04-05 Continuité : retour Port-Libre, emploi, assistance ou activité accessible, représentation et recours selon contexte ; aucune solution dépend exclusivement d'un paiement impossible.
- V20-04-06 Définir tests de reprise après perte de navire, détention, blessure, insolvabilité et absence ; préserver conséquences, droits et coûts réels.
- V20-04-07 Mesurer durée logique sans décision significative, répétition de détentions, temps jusqu'à voie de reprise et disponibilité de choix ; seuils à fixer avant recette et non masqués par avance accélérée.
- V20-04-08 Dérogations de jouabilité explicites et auditables ; mêmes règles fondamentales PNJ/joueur.

## Laboratoires reproductibles à implémenter
A — marin fatigue 70, repos et tâches concurrentes ; appliquer priorités reçues, vérifier qu'un seul poste est occupé.

B — personnage 0 PO, sans navire, tester une voie non financière réelle (service, assistance ou recours) avec acteurs et moyens existants.

C — 3 retries successifs sans ressources : arrêt/replanification selon politique, aucune boucle par tick.

D — garde pleine et mandat expiré : alternatives institutionnelles, historique et durée réelle, aucun reset.

Variables : modifier uniquement les entrées déclarées, conserver seed/config/version/snapshot, comparer état avant/après, événements et invariants. Les calculs sont pédagogiques, non résultats mesurés. Utiliser un fork, aucune mutation originale.

## Arbitrage et alternatives
Retenir garde-fous de continuité mesurables, sans invulnérabilité ni mort définitive. Rejeter succès forcé, remplacement d'avatar automatique et rançon obligatoire. Les mécanismes précis et plafonds anti-blocage doivent être reçus avant v0.20.

## Recette
- Aucune double tâche
- besoins consommés une fois
- mandat borné
- récupération sans paiement obligatoire
- détention répétée détectée
- PNJ autonome sans joueur.

## Limites et sources
[Spécification v0.20](../../specs/V0.20.md), [règles](../../GAME_RULES.md), [laboratoire](../../design/WORLD_LABORATORY.md). Les règles reçues v0.14–19 priment ; aucun chantier différé n'est implicitement livré.
