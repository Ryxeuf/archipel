# Économie d’Archipel — référentiel de conception
Décisions validées le 8 décembre 2026, ateliers 1 à 7. Ce référentiel décrit la cible ; il ne décrit pas l'état livré. Le contrat de réalisation immédiat est [V0.14](../specs/V0.14.md). Les paramètres chiffrés des ateliers étaient illustratifs. Les règles numérotées ci-dessous et dans les six documents associés constituent les 134 arbitrages validés ; leurs modalités détaillées sont des propositions de réalisation, non de nouveaux arbitrages utilisateur.

## Atelier 1 — Modèle hybride (12 décisions)
- E01 Population ordinaire agrégée, par localité.
- E02 PNJ importants individualisés et persistants.
- E03 Un habitant ordinaire peut être individualisé ; conserver son identité ensuite et retirer sa part des agrégats (effectif, emploi, fonds).
- E04 Chaque établissement a ses stocks et sa trésorerie.
- E05 Main-d’œuvre limitée par la population.
- E06 Production conditionnée par des intrants réels.
- E07 Marchés locaux avec offres d’achat et de vente.
- E08 Libre propriété des établissements par joueurs et PNJ.
- E09 Faillite et reprise possibles.
- E10 Croissance et déclin des localités.
- E11 Circulation réelle de la monnaie.
- E12 Aucun marché mondial instantané.

## Modèle fonctionnel commun
Monde : géographie, ressources, climat. Localité : population agrégée, administration, infrastructures et marché. Établissement : activité, propriétaire, responsable, effectif, actifs, recettes, politique de gestion. Personnage : identité, compétences, patrimoine, disponibilité, connaissances, objectifs. Les acteurs économiques incluent ménages agrégés, établissements, capitaines et collectivités. Un marché n'est pas un acteur propriétaire. Les règles métier sont partagées entre joueur et PNJ ; le niveau de détail de leur simulation peut différer.

Unité de bien et unité monétaire entières (ou sous-unités entières configurées) ; identifiants stables, quantités non négatives ; réservation incluse dans le total et jamais disponible deux fois. Propriété, lieu et garde distincts. Chaque transfert est équilibré ; les transformations, extractions, consommations et sources/puits explicites sont journalisés. Pas de points d’action, classes imposées ni création implicite pour arranger le joueur. Séparer vérité du monde, connaissance individuelle et représentation visuelle.

## Références et traçabilité
| Atelier | Référentiel | Décisions |
|---|---|---:|
| 1 | Ce document | 12 |
| 2 | [Marchés et propriété](MARKETS_AND_OWNERSHIP.md) | 13 |
| 3 | [Ressources et production](RESOURCES_AND_PRODUCTION.md) | 17 |
| 4 | [Population et travail](POPULATION_AND_LABOR.md) | 19 |
| 5 | [Monnaie](MONETARY_SYSTEM.md) | 23 |
| 6 | [Temps](TIME_AND_SIMULATION.md) | 27 |
| 7 | [Développement](ECONOMIC_DEVELOPMENT.md) | 23 |
| Total | | 134 |

## Déploiement
v0.14 : économie régionale bornée, cinq biens existants, établissements fixes, ménages agrégés, marché et transport, comptabilité, continuité et laboratoire. v0.15 : autonomie humaine, délégation et gestion individuelle. v0.16 : risques maritimes et butin. v0.17 : factions, fiscalité régionale, droits. v0.18 : contrats et information. v0.19 : navires. Des lots complémentaires à planifier couvrent entrepreneuriat, banques, immobilier, démographie et localités dynamiques ; leur ordre dépend des prérequis, pas d'un engagement de livraison avant l'alpha. Voir [roadmap](../ROADMAP.md).
