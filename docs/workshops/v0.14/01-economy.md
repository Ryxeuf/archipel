# v0.14 — Atelier 01 : Économie hybride

**Statut de l'archive : reconstitution enrichie**, et non transcription intégrale du chat. Le référentiel Git ci-dessous est reproduit sans modification ; les exemples, laboratoires et recettes sont des reconstitutions pédagogiques, pas les données originales vérifiées. Source figée : [ECONOMY.md](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/ECONOMY.md). [Spécification](../../specs/V0.14.md).

## Intention et situation de jeu
Un port de 20 habitants, dont 12 actifs, et un atelier de quatre postes ; 2 personnages individualisés issus du groupe actif.

## Discussion et arbitrage
Comparer population agrégée, individualisation complète et hybride. Retenir hybride : les activités ordinaires sont agrégées, les personnages significatifs persistent. Une individualisation retire effectif, statut, emploi et patrimoine correspondant avant création.

## Laboratoire reproductible (proposé)
Effectif initial=20; individualisés=2; agrégat=18; actifs agrégés=10 si les deux étaient actifs; postes libres=max(0,4−effectif affecté). Varier population 10–100, postes 0–40, individualisations 0–population. Afficher total, actifs, emplois, fonds avant/après. Ne pas confondre postes et actifs.

## Scénarios de recette (à automatiser)
Individualiser deux actifs, sauvegarder et reprendre ; le total reste 20. Fermer un établissement : ses biens et personnes ne disparaissent pas. Comparer production avec et sans main-d’œuvre. Un port non découvert fonctionne aussi.

## Référentiel validé conservé intégralement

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


## Trace et limites
Aucun test exécuté. Les chiffres ci-dessus sont des exemples isolés ; les paramètres effectivement livrés et les arbitrages du référentiel/spec priment. Les présentations originales complètes, incluant la formulation initiale des laboratoires, n'ont pas été retrouvées par recherche des conversations.
