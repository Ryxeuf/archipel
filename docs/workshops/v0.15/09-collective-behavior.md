# v0.15 — Atelier 09 : Comportement collectif et organisations

**Archive reconstituée et enrichie**, pas transcription intégrale du chat. La liste numérotée du référentiel validé est reproduite telle qu'elle figure dans Git, sans reformulation. Les situations et laboratoires sont des reconstitutions ou exemples nouveaux, jamais présentés comme originaux vérifiés. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/COLLECTIVE_BEHAVIOR.md) · [Spécification](../../specs/V0.15.md).

## Intention et situation de jeu
Trois marchands souhaitent partager une escorte et un entrepôt sans fusionner leurs patrimoines.

## Discussion, choix et conséquences
Coopération informelle, association, organisation et faction distinctes, évolution non obligatoire. Consentement, engagements, contribution réelle, usage vs transfert, gouvernance et mandats, objectifs communs et personnels, mutinerie et scission sans seuil automatique.

## Laboratoire à reproduire
Trois participants contribuent 100, 150 et 250 PO à un service de 500 PO. Varier contributions, droits d'usage et règles de retrait ; total=500, aucun actif créé. Comparer contrat collectif, entreprise commune et service indépendant ; afficher trésoreries privées, fonds réservés, engagements et pouvoir d'autorité. Un participant peut refuser un ordre non autorisé.

## Scénarios de recette
Accord ne crée pas membres ou monnaie ; retrait conserve dettes ; partage de mémoire seulement explicitement acquis ; scission sans duplication ; opposition ne produit pas révolte automatique ; organisation survit au départ du chef.

## Référentiel validé intégral

# Comportements collectifs et organisations — atelier 9 de la v0.15

Statut : principes validés par Rémy ; modalités ci-dessous proposées pour réalisation. Voir [référentiel](NPC_AUTONOMY.md) et [spécification v0.15](../specs/V0.15.md). Aucune fonctionnalité n'est déclarée livrée ici.

## Principes validés (41)

- N9-01 Distinction entre coopération ponctuelle, groupe informel, association, organisation et faction
- N9-02 Évolution des groupes sans progression hiérarchique obligatoire
- N9-03 Objectifs collectifs distincts des motivations individuelles
- N9-04 Coopération spontanée entre personnages sans intervention nécessaire du joueur
- N9-05 Formation de groupes selon les expériences, affinités et intérêts communs
- N9-06 Possibilité pour les PNJ de proposer des projets collectifs
- N9-07 Acceptation individuelle des projets et engagements proposés
- N9-08 Complémentarité des compétences dans la constitution des équipes
- N9-09 Mise en commun de ressources, compétences, travail et connaissances
- N9-10 Distinction entre mise à disposition et transfert de propriété des biens
- N9-11 Accords collectifs définissant contributions, responsabilités et conditions de retrait
- N9-12 Partage contractuel des bénéfices, pertes et résultats réellement obtenus
- N9-13 Organisations disposant d'une identité persistante indépendante de leurs dirigeants
- N9-14 Patrimoine et trésorerie collectifs distincts de ceux des membres
- N9-15 Modèle commun et extensible pour les différents types d'organisations
- N9-16 Appartenances multiples pouvant entraîner des conflits d'intérêts
- N9-17 Gouvernances variées adaptées aux organisations
- N9-18 Distinction entre autorité officielle, légitimité et influence informelle
- N9-19 Décisions collectives respectant les règles de gouvernance et les autorisations
- N9-20 Conflits internes résultant de divergences réelles entre les membres
- N9-21 Possibilité d'émergence de revendications collectives
- N9-22 Mutineries nécessitant mécontentement, communication, coordination et possibilité réelle d'action
- N9-23 Résolution des conflits par discussion, négociation, compensation ou réorganisation
- N9-24 Possibilité de scission et de fusion des organisations
- N9-25 Transferts de patrimoine sans duplication lors des restructurations
- N9-26 Cycle de vie des organisations incluant création, développement, crise et dissolution
- N9-27 Persistance des personnages et de leur histoire après dissolution d'une organisation
- N9-28 Émergence d'une culture collective fondée sur les comportements et événements réels
- N9-29 Distinction entre valeurs déclarées et pratiques effectives d'une organisation
- N9-30 Recrutement influencé par la réputation, la culture et les objectifs collectifs
- N9-31 Mémoire collective fondée sur les documents et connaissances effectivement partagés
- N9-32 Intelligence collective exercée par les membres, responsables et politiques autorisées
- N9-33 Réutilisation du moteur décisionnel et des opérations métier communes
- N9-34 Coordination des plans collectifs par réservations, responsabilités et arbitrages
- N9-35 Coopération distante soumise aux délais réels de communication
- N9-36 Organisations pouvant influencer durablement l'économie et la société
- N9-37 Coexistence de factions initiales conçues manuellement et de factions émergentes
- N9-38 Liberté du joueur de fonder, rejoindre, diriger ou quitter des organisations
- N9-39 Interface de gestion collective proportionnée aux responsabilités du joueur
- N9-40 Laboratoire des comportements collectifs, conflits et trajectoires organisationnelles
- N9-41 Introduction progressive des organisations complexes selon les dépendances de la roadmap

## Modalités fonctionnelles et vision

Coopération ponctuelle et groupes informels ne sont pas des personnes morales. Proposition : auteur, objectif, participants invités, contributions, durée, conditions, accord/refus/expiration. Aucune réservation chez un invité avant accord ; démarrage seulement après vérification atomique des ressources, disponibilités et permissions. Mise à disposition = garde/droit d'usage, pas transfert de propriété. Projet simple de réparation, formation ou chargement pour équipages/établissements existants ; gains réels selon contrats existants, pas de partage financier avancé. Groupes informels déduits d'interactions significatives, sans trésorerie ni chef inventé. Griefs connus et communiqués -> proposition de négociation -> acceptation/refus individuel -> résultat réel et évolution relationnelle. Pas de mutinerie automatique ni de combat interne.

Organisation persistante : id, membres/engagements, responsable, autorité, actifs/compte par références, objectifs, politiques, mémoire partagée, histoire. Décisions par acteurs habilités, pas de conscience omnisciente. Départ du dirigeant ne change pas propriétaire ni identifiant. Coordination par réservation exclusive des actifs, postes, fonds et temps ; pas de double emploi. Culture déclarée distincte des pratiques observées, influence informelle distincte de mandat. Gouvernance par direction au premier lot ; votes, conseil, élection, parts, alliances et affiliations complexes à terme. Fusion/scission/liquidation traitent droits, dettes, tiers et actifs sans duplication, conservent historiques et personnes ; règles détaillées à arbitrer avant réalisation. Factions initiales et émergentes v0.17+, contrats/projets interorganisationnels et communication distante v0.18+, flottes et entrepreneuriat dédiés. Laboratoire suit projets, contributions, conflits, départs, échecs, conservation, sans quota de groupes.


## Limites
Aucun test exécuté ; les paramètres proposés restent à calibrer. La présentation de chat intégrale n'a pas été retrouvée. Les règles et arbitrages du référentiel/spec priment.
