# v0.14 — Atelier 03 : Ressources, production et environnement

**Statut de l'archive : reconstitution enrichie**, et non transcription intégrale du chat. Le référentiel Git ci-dessous est reproduit sans modification ; les exemples, laboratoires et recettes sont des reconstitutions pédagogiques, pas les données originales vérifiées. Source figée : [RESOURCES_AND_PRODUCTION.md](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/RESOURCES_AND_PRODUCTION.md). [Spécification](../../specs/V0.14.md).

## Intention et situation de jeu
Forêt de capacité 1000, stock 600, mine de 2000, atelier consommant deux bois par planche.

## Discussion et arbitrage
Génération déterministe et réserves communes, renouvellement conditionnel, épuisement non renouvelable, recettes génériques avec temps/outils/qualité, droits d'exploitation distincts. Pas d'apparition gratuite pour une commande.

## Laboratoire reproductible (proposé)
Exemple proposé v0.14 : R'=min(K,max(0,R−extraction)+r×S×(1−S/K)), S=max(0,R−extraction), r=.08/j, K=1000. À R=600, extraction=100, S=500, renouvellement=20, stock 520 (avant règle d'arrondi). Mine 2000−100=1900. Deux bois produisent une planche si temps et poste disponibles. Varier extraction, r, K, travailleurs.

## Scénarios de recette (à automatiser)
Récolte joueur et PNJ sur même réserve ; extraction au-delà impossible. Mine épuisée ne se régénère pas ; forêt à zéro ne repart pas seule selon formule proposée. Recette consomme intrants une fois, qualité et usure observables.

## Référentiel validé conservé intégralement

# Ressources et production
Atelier 3 — cible validée ; périmètre immédiat : [v0.14](../specs/V0.14.md).

## Décisions (17)
- R01 Répartition selon géographie, biomes et géologie.
- R02 Génération déterministe et persistante.
- R03 Ressource réelle distincte de la connaissance.
- R04 Régénération naturelle conditionnelle.
- R05 Surexploitation et conséquences environnementales.
- R06 Épuisement réel des gisements non renouvelables.
- R07 Replantation et gestion des ressources possibles.
- R08 Exploitation individuelle, collective et professionnelle.
- R09 Réserves naturelles communes aux joueurs et PNJ.
- R10 Terrain, droit d'exploitation et marchandises distincts.
- R11 Exploitation libre des territoires sauvages non revendiqués.
- R12 Recettes génériques : intrants, temps, compétences, équipements.
- R13 Usure et entretien des équipements.
- R14 Qualité manufacturière liée au savoir-faire.
- R15 Péremption et conservation alimentaire.
- R16 Recyclage de certains matériaux.
- R17 Catalogue extensible sans changer les règles fondamentales.

## Règles de réalisation proposées
Ressource naturelle = identifiant de zone, type, réserve courante/maximale, paramètres de renouvellement, état et droits. Les gisements minéraux ne se régénèrent pas. Forêts et zones de pêche récupèrent en fonction de leur réserve et milieu ; une réserve à zéro ne redémarre pas par magie (replantation ou recolonisation explicitement modélisée). Cultures : terrain, travail, intrants et maturation. Conditions environnementales telles que vent/fertilité ne sont pas forcément des biens stockables. La connaissance d'un gisement est individuelle : inconnu, soupçonné, identifié, prospecté ; l'épuisement réel ne met pas à jour à distance une ancienne estimation.

Extraction individuelle et professionnelle utilisent le même gisement et la même opération de prélèvement. Limiter par réserve, capacité et travail ; enregistrer la création du bien contre diminution du gisement. Replantation consomme temps/ressources, avec maturation ultérieure. Les droits d'accès ne changent pas la propriété des biens déjà extraits. Dans un territoire sauvage libre, aucun permis ; les territoires administrés pourront appliquer autorisation, concession et redevance.

Recette : identifiant, intrants/sorties, durée, poste/outils, compétence minimale, travail nécessaire, sous-produits éventuels. Au démarrage, réserver intrants, temps et stockage ; à la fin, consommer et produire atomiquement ; suspension si prérequis perdu, annulation libérant les réservations non consommées. Les équipements peuvent s'user et nécessiter maintenance ; éviter les dépendances circulaires bloquantes par recettes rudimentaires et réserves explicites. Qualité par lot ou objet lorsque pertinente, pas un identifiant par morceau de bois. Péremption par lots, conservation et pertes journalisées ; recyclage à rendement non créateur de matière.

Catalogue cible : bois/pierre/minerais, plantes et denrées, produits intermédiaires (planches, ferrures, lingots, tissus, cordages), consommables et produits manufacturés (outils, voiles, armes, mobilier), biens de luxe. Pas de liste définitive ni de valeurs approuvées. v0.14 conserve bois, fer (abstraction de la filière minière), vivres, planches, ferrures ; 2 bois → 1 planche et 2 fer → 1 ferrure. Récolte et extraction existantes raccordées aux réserves communes. Prospection avancée, concessions, replantation avec maturation, qualité, péremption, filières détaillées et usure fine sont des extensions.


## Trace et limites
Aucun test exécuté. Les chiffres ci-dessus sont des exemples isolés ; les paramètres effectivement livrés et les arbitrages du référentiel/spec priment. Les présentations originales complètes, incluant la formulation initiale des laboratoires, n'ont pas été retrouvées par recherche des conversations.
