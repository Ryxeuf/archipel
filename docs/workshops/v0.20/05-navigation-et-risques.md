# v0.20 — Atelier 05 : Navigation, commerce et risques

10 décembre 2026. Nouvelle présentation sous validation globale explicite de la poursuite et des recommandations ; détails délégués, non validés individuellement. Aucun test de moteur exécuté. [Programme](../../specs/V0.20_DESIGN_PLAN.md).

## Situation et intention
Un convoi commercial évite une perturbation météo connue, un explorateur suit un itinéraire différent et un capitaine indépendant doit renoncer à un trajet trop coûteux.

## Mécanismes et principes identifiés
- V20-05-01 Un moteur maritime commun pour navigation, rencontres, commerce, pêche, combat et assistance.
- V20-05-02 Position, cap, orientation, vitesse et connaissance distincts ; vent/météo régionaux déterministes, polaires et charge cohérentes ; ne pas réintroduire ancien multiplicateur pour même effet.
- V20-05-03 Trajets réels, coûts de vivres/temps/salaires, escales et services selon règles reçues.
- V20-05-04 Risques émergents et perçus distincts, pas de quotas d'attaques, niveau régional ou scaling artificiel.
- V20-05-05 Vérifier commerce paisible, exploration libre et activité pirate facultative ; rencontre, reddition, récupération et butin selon droits.
- V20-05-06 Mesurer trajets, retards, pertes, disponibilité, rentabilité, diversité de stratégies, routes abandonnées et reprise.
- V20-05-07 Courants, marées, profondeur avancée, voies d'eau et pompes reportés.

## Laboratoires reproductibles à implémenter
A — trajet 300 unités à 60 u/h =5h, détour 360 à 90=4h ; comparer coût total et risque connu.

B — achat 160, coûts 100, revente 300 : marge réalisée 40 si encaissée ; retard augmente coûts selon règles, pas bonus narratif.

C — aucune attaque sur 30j : valide si causalité réelle ; comparer avec perturbation autorisée sur fork.

D — navire endommagé, retour/dépôt/assistance selon capacités ; sauvegarder au milieu et comparer.

Variables : modifier uniquement les entrées déclarées, conserver seed/config/version/snapshot, comparer état avant/après, événements et invariants. Les calculs sont pédagogiques, non résultats mesurés. Utiliser un fork, aucune mutation originale.

## Arbitrage et alternatives
Retenir navigation et risque communs, parcours indépendants sans quotas ; rejeter itinéraires gratuits, danger artificiellement adapté au joueur et économie séparée pour pirates.

## Recette
- Même vent et état même trajet
- pas d'usure sans cause
- commerce sans confrontation
- perte et garde conservées
- retraite et secours réels
- retour Port-Libre accessible selon garanties.

## Limites et sources
[Spécification v0.20](../../specs/V0.20.md), [règles](../../GAME_RULES.md), [laboratoire](../../design/WORLD_LABORATORY.md). Les règles reçues v0.14–19 priment ; aucun chantier différé n'est implicitement livré.
