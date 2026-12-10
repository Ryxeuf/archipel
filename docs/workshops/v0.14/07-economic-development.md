# v0.14 — Atelier 07 : Développement économique et localités

**Statut de l'archive : reconstitution enrichie**, et non transcription intégrale du chat. Le référentiel Git ci-dessous est reproduit sans modification ; les exemples, laboratoires et recettes sont des reconstitutions pédagogiques, pas les données originales vérifiées. Source figée : [ECONOMIC_DEVELOPMENT.md](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/ECONOMIC_DEVELOPMENT.md). [Spécification](../../specs/V0.14.md).

## Intention et situation de jeu
Un chantier possède 800 PO et veut doubler ses quatre postes ; une crise réduit ses recettes.

## Discussion et arbitrage
Croissance par investissement et infrastructure réelle, entreprise/bâtiment/propriétaire distincts, spécialisation, restructuration, liquidation, responsabilité limitée et garanties, évolution des localités sans seuil magique.

## Laboratoire reproductible (proposé)
Trésorerie 800, recettes 120/j, coûts 150/j : déficit 30/j, autonomie théorique 26,7 j à flux constants. Investissement 400 réduit à 13,3 j si rien ne change. Varier demande/coûts/investissement et comparer scénarios. Après épuisement, dépenses stoppées ou obligations, pas solde négatif artificiel.

## Scénarios de recette (à automatiser)
Déficit n'implique pas disparition ; liquidation transfère biens explicitement, travailleurs persistent. Reprise d'un bâtiment sans réinitialiser histoire. Croissance impossible sans ressources, place et personnel. Port-Libre garde garanties.

## Référentiel validé conservé intégralement

# Faillites, reprise et développement économique
Atelier 7 — cible validée ; périmètre immédiat : [v0.14](../specs/V0.14.md).

## Décisions (23)
- D01 Cycle de vie complet et persistant des établissements.
- D02 Création motivée par opportunité économique réelle.
- D03 Croissance par investissements concrets, pas niveaux arbitraires.
- D04 Spécialisation, diversification, intégration verticale.
- D05 Transferts physiques entre établissements du même propriétaire.
- D06 Déficit, manque de liquidités et faillite distincts.
- D07 Restructuration possible avant fermeture.
- D08 Liquidation avec récupération et redistribution des actifs.
- D09 Responsabilité limitée par défaut, garanties contractuelles explicites.
- D10 Reprise des établissements fermés.
- D11 Croissance et déclin dynamiques des localités.
- D12 Attractivité multifactorielle économique et sociale.
- D13 Naissances, décès et migrations comptabilisés.
- D14 Capacités physiques limitées des infrastructures.
- D15 Construction exige terrain, matériaux, travailleurs et temps.
- D16 Bâtiment, établissement et propriétaire distincts.
- D17 Reconversion et abandon des bâtiments.
- D18 Développement régional interdépendant.
- D19 Résilience sans création cachée de ressources.
- D20 Protection économique des services essentiels pour les nouveaux joueurs.
- D21 Monopoles possibles mais contestables.
- D22 Chronologie persistante des événements économiques.
- D23 Historique interne distinct des informations connues.

## Règles de réalisation proposées
Cycle : projet/construction, activité, expansion, difficulté, restructuration, sommeil, liquidation, fermeture/abandon, reprise. Un déficit sur une période n'implique pas l'insolvabilité. Trésorerie libre, fonds réservés, créances et dettes séparés ; obligations exigibles non payées = incident explicite. Avant fermeture : réduction production et charges, recherche fournisseurs/financement, vente de stocks, reconversion. La liquidation vend/transfère les actifs, libère la main-d'œuvre, règle les créanciers selon priorité à définir, constate pertes de créance ; ne supprime pas arbitrairement biens ou espèces. Responsabilité limitée par défaut ; seuls actifs professionnels et garanties consenties sont exposés. Pas de saisie automatique du navire personnel.

Création/expansion : demande solvable, rentabilité attendue, capital, emplacement et droits, intrants, équipements, travailleurs et temps. Améliorer des capacités concrètes. Les établissements restent distincts même sous propriétaire commun. Bâtiment vacant peut être repris, loué ou reconverti après travaux ; abandon et ruines persistants.

Localité : population, logements, emplois, revenus, nourriture, eau, sécurité, fiscalité, infrastructures, accès maritime, services, ressources et réputation. Taille descriptive, pas de niveau magique. Les migrations consomment transport et places d'accueil ; les naissances/décès sont sources/puits démographiques. Construction progressive, capacité réelle de quai/entrepôt/atelier/logement. La crise d'une filière se transmet aux fournisseurs, clients et routes. Historique daté interne, événements publics révélés par information et témoins.

Résilience : réserves réelles, subsistance prélevée, recettes alternatives, recyclage, importations physiques depuis réserve/région identifiée, reprise et investissement public financés. Port-Libre garde plusieurs moyens d'accès aux services essentiels et une boucle débutant viable ; tester sans gratuité cachée. Monopole contestable via alternatives, concurrence, importations, découverte, coûts et risques, pas de plafond arbitraire.

v0.14 : établissements fixes, indicateurs, difficulté, impayés, suspension/reprise, réserve de secours et historique ; pas de liquidation juridique complète, acquisition, construction terrestre ni démographie dynamique. Lots ultérieurs : entrepreneuriat, immobilier, finance, migrations et localités dynamiques, puis territoires/colonisation. Les priorités juridiques détaillées et paramètres de croissance restent à arbitrer.


## Trace et limites
Aucun test exécuté. Les chiffres ci-dessus sont des exemples isolés ; les paramètres effectivement livrés et les arbitrages du référentiel/spec priment. Les présentations originales complètes, incluant la formulation initiale des laboratoires, n'ont pas été retrouvées par recherche des conversations.
