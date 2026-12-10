# v0.14 — Atelier 04 : Population, travail et besoins

**Statut de l'archive : reconstitution enrichie**, et non transcription intégrale du chat. Le référentiel Git ci-dessous est reproduit sans modification ; les exemples, laboratoires et recettes sont des reconstitutions pédagogiques, pas les données originales vérifiées. Source figée : [POPULATION_AND_LABOR.md](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/POPULATION_AND_LABOR.md). [Spécification](../../specs/V0.14.md).

## Intention et situation de jeu
20 habitants, 12 actifs, 8 postes occupés, employeur offrant 3 PO/j à quatre nouveaux travailleurs.

## Discussion et arbitrage
Besoins vitaux/matériels/sociaux/personnels, travail réel limité par population et temps, salaire négocié, chômage, mobilité, formation et consommation financée. Pas de classe ou AP ; automatiser routine.

## Laboratoire reproductible (proposé)
Actifs libres=12−8=4 ; embauche 4 coûte 12 PO/j ; consommation 20 rations/j si une par personne. Varier salaire, trésorerie et emplois. Avec 30 PO, paie complète de 12 pendant deux jours puis 6 disponibles ; obligation résiduelle selon contrat, pas d'argent gratuit.

## Scénarios de recette (à automatiser)
Embaucher au-delà du disponible échoue, départ libère poste. Besoin sans pouvoir d'achat reste réel. Formation prend du temps, aucune double tâche. Migration conserve effectifs et actifs.

## Référentiel validé conservé intégralement

# Population, travail et consommation
Atelier 4 — cible validée ; périmètre immédiat : [v0.14](../specs/V0.14.md).

## Décisions (19)
- L01 Besoins vitaux, matériels, sociaux et personnels.
- L02 Besoins communs et aspirations individuelles.
- L03 Population agrégée répartie selon son pouvoir d'achat.
- L04 Consommation réelle financée par revenus et épargne.
- L05 Marché du travail fondé sur offres et travailleurs disponibles.
- L06 Salaires négociés selon compétences, rareté et conditions.
- L07 Plusieurs types de contrats de travail.
- L08 Rémunération possible par bénéfices ou butin.
- L09 Disponibilité et fatigue limitent le travail, sans points d'action.
- L10 Repos et quarts automatisables.
- L11 Formation et mobilité professionnelle sans classes.
- L12 Patrimoine et investissement individuels des PNJ importants.
- L13 Services intégrés au modèle économique.
- L14 Chômage et recherche autonome d'emploi.
- L15 Migrations motivées par opportunités et conditions de vie.
- L16 Déplacements physiques ou flux de transport explicites des migrants.
- L17 Résilience face aux crises sociales.
- L18 Mêmes règles fondamentales pour joueurs et PNJ.
- L19 Besoins courants automatisables et microgestion limitée.

## Règles de réalisation proposées
Chaque localité a des groupes agrégés de ménages selon pouvoir d'achat, population active, travailleurs affectés et disponibles, qualification et épargne. Comptabiliser séparément les personnages individualisés ; un recrutement ne crée ni habitant ni fonds. Une individualisation transfère une part déterministe de patrimoine et retire exactement une personne de son groupe ; un départ maritime libère l'affectation à terre. Personnes résidentes, en transit et embarquées ne sont jamais comptées deux fois.

Offre d'emploi : employeur, lieu, poste, compétence, effectif, salaire, durée, conditions, avantages. Les travailleurs comparent rémunération et préférences, et ne travaillent pas simultanément à des tâches incompatibles. Salaires dus distincts des versements effectifs ; impayé journalisé, pas de création d'argent. Contrats permanents, temporaires, à la tâche, maritimes, apprentissage et association ; partage de butin net selon contrat ultérieur. Les avantages en nature consomment des biens réellement détenus.

La population achète selon besoins, budget, réserves et prix ; distinguer besoin potentiel, demande solvable et consommation effective. Alimenter d'abord les besoins essentiels ; une pénurie engendre un manque mesuré, pas un achat fictif. Les groupes évoluent avec revenus/épargne ; pas de caste imposée. Santé, logement, sécurité, relations et aspirations influencent les décisions à terme. Un service produit un effet (réparation, formation, transport, information, etc.) en contrepartie de travail, temps et rémunération.

Le repos et les quarts sont des tâches avec contraintes de disponibilité ; fatigue et apprentissage dépendent du travail réellement effectué. Conserver la possibilité de voyager seul et déléguer les besoins courants. Le chômage entraîne recherche d'emploi, adaptation des dépenses et éventuellement migration, sans assimilation automatique à la criminalité. Migrants retirés à l'origine, comptés en transit puis ajoutés à destination ; ressources et patrimoine accompagnent le flux selon les règles de transport.

v0.14 : effectifs agrégés, groupes de pouvoir d'achat, offres/recrutement simplifiés, salaires et alimentation réelle ; conserver contrats et compétences maritimes existants. v0.15 : individus, fatigue, aspirations, contrats et délégation avancés. Démographie, logement, migration et besoins non alimentaires détaillés à planifier.


## Trace et limites
Aucun test exécuté. Les chiffres ci-dessus sont des exemples isolés ; les paramètres effectivement livrés et les arbitrages du référentiel/spec priment. Les présentations originales complètes, incluant la formulation initiale des laboratoires, n'ont pas été retrouvées par recherche des conversations.
