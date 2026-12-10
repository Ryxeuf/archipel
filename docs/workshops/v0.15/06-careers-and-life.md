# v0.15 — Atelier 06 : Carrières et trajectoires

**Archive reconstituée et enrichie**, pas transcription intégrale du chat. La liste numérotée du référentiel validé est reproduite telle qu'elle figure dans Git, sans reformulation. Les situations et laboratoires sont des reconstitutions ou exemples nouveaux, jamais présentés comme originaux vérifiés. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/CAREERS_AND_LIFE.md) · [Spécification](../../specs/V0.15.md).

## Intention et situation de jeu
Un pêcheur expérimenté souhaite devenir navigateur tout en continuant à gagner sa vie ; un capitaine cherche un marin polyvalent.

## Discussion, choix et conséquences
Compétence, qualification, activité, profession, fonction et statut séparés. Apprentissage par pratique, observation ou formation réelle ; reconversion conserve compétences. Recrutement réciproque, mobilité liée à opportunités, promotion par responsabilité réelle, indépendance financée.

## Laboratoire à reproduire
Proposition de fixture : navigation 15, enseignant 40, seuil 20 pour cap automatique ; formation 4h si enseignant >=35 et écart >10 selon règles historiques. Varier niveaux, temps et disponibilité. Afficher compétences avant/après selon règle de progression reçue (ne pas inventer gain), emploi du temps et salaire. Comparer spécialiste et polyvalent.

## Scénarios de recette
Formation indisponible si participants occupés ; reconversion ne perd pas compétence pêche ; promotion nécessite poste réel ; départ et réembauche conservent identité ; carrière possible sans joueur ; retraite et progression non artificielles.

## Référentiel validé intégral

# Carrières et trajectoires — atelier 6 de la v0.15

Statut : principes validés par Rémy ; modalités ci-dessous proposées pour réalisation. Voir [référentiel](NPC_AUTONOMY.md) et [spécification v0.15](../specs/V0.15.md). Aucune fonctionnalité n'est déclarée livrée ici.

## Principes validés (35)

- N6-01 Distinction entre compétences, qualifications, activités, métiers, fonctions et statuts
- N6-02 Professions émergentes à partir des activités réellement exercées
- N6-03 Catalogue extensible de professions sans classes imposées
- N6-04 Spécialisation et polyvalence déterminées par le temps, les expériences et les préférences
- N6-05 Progression professionnelle fondée sur les compétences et l'expérience réelles
- N6-06 Multiples voies d'apprentissage et de formation
- N6-07 Formation consommant le temps disponible de l'apprenant et du formateur
- N6-08 Contrats d'apprentissage associant travail, formation et rémunération éventuelle
- N6-09 Choix professionnels influencés par les aspirations, les conditions économiques et les relations
- N6-10 Reconversion professionnelle volontaire ou liée aux événements du monde
- N6-11 Conservation des compétences acquises après un changement de métier
- N6-12 Distinction entre maîtrise acquise et aisance opérationnelle liée à la pratique récente
- N6-13 Statuts professionnels cumulables sans hiérarchie obligatoire
- N6-14 Cumul d'activités limité par la disponibilité, les engagements et les besoins
- N6-15 Promotions répondant à des besoins réels et nécessitant les capacités adaptées
- N6-16 Possibilité de refuser une promotion ou une responsabilité
- N6-17 Distinction entre expertise technique, pédagogie et capacités managériales
- N6-18 Indépendance professionnelle financée par un patrimoine réellement acquis
- N6-19 Création d'activités indépendantes conditionnée par des moyens et opportunités réels
- N6-20 Mobilité géographique fondée sur les opportunités connues et les attaches personnelles
- N6-21 Recrutement autonome et mutuellement accepté entre PNJ
- N6-22 Départ d'un équipage ou d'un employeur sans suppression du personnage
- N6-23 Transmission des responsabilités et remplacement des spécialistes indisponibles
- N6-24 Trajectoires de vie émergentes sans scénario professionnel prédéfini
- N6-25 Possibilité de connaître des échecs, des reconversions et des reprises d'activité
- N6-26 Possibilité de conserver une situation professionnelle stable sans ambition supplémentaire
- N6-27 Individualisation des habitants déclenchée également par les activités autonomes des PNJ
- N6-28 Conservation des identités individualisées lors du passage à une simulation simplifiée
- N6-29 Retraite professionnelle volontaire sans création artificielle de revenus
- N6-30 Distinction entre qualifications, titres descriptifs, surnoms et titres officiels
- N6-31 Reconnaissance professionnelle fondée sur les réalisations connues
- N6-32 Trajectoires professionnelles générant des opportunités et missions pour tous les acteurs
- N6-33 Liberté du joueur de changer et cumuler les orientations professionnelles
- N6-34 Possibilité à terme pour le joueur de travailler sous la responsabilité d'un PNJ
- N6-35 Laboratoire des trajectoires professionnelles et de la mobilité sociale

## Modalités fonctionnelles et vision

Qualification calculée à partir des capacités, métier descriptif des activités, fonction attribuée, statut contractuel ou patrimonial. Aucun niveau global ni classe. Préserver les cinq compétences et règles de progression existantes, notamment formation à quai 4 h, enseignant >=35 et écart >10 ; formation et pratique réellement effectuées, temps des deux participants réservé, pas de progression par simple affectation. Maîtrise conservée ; perte d'aisance liée à inactivité reportée. Expertise, pédagogie, commandement distincts ; compétences transversales avancées reportées.

Offre d'emploi réelle : poste, lieu, rémunération, durée, conditions, capacité, émetteur ; candidat et employeur évaluent et acceptent ; réservation et validation atomique au recrutement. Contrat : employeur, salarié, début/fin, tâches, solde, obligations, état, motif de fin ; apprentissage simple par temps de formation réservé. Promotions = poste vacant + capacité + accord + autorité. Départ en mer différé à escale accessible, conserver identité, biens, solde acquise, compétences, relations, mémoire. Libérer affectations, postes et réservations non consommées. Migration physique par voyage existant, population agrégée et individus comptés une fois ; pas de transport de passagers général. Travail indépendant simple (récolte, pêche, vente) si accès et moyens. Patrimoine issu de transactions réelles. Retraite sans revenu magique, création d'entreprises, achat autonome de navires, joueur salarié et succession reportés. Laboratoire observe parcours, chômage, impayés, formations, stabilité et transitions sans quota imposé.


## Limites
Aucun test exécuté ; les paramètres proposés restent à calibrer. La présentation de chat intégrale n'a pas été retrouvée. Les règles et arbitrages du référentiel/spec priment.
