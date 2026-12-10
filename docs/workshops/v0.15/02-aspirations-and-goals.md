# v0.15 — Atelier 02 : Aspirations et objectifs

**Archive reconstituée et enrichie**, pas transcription intégrale du chat. La liste numérotée du référentiel validé est reproduite telle qu'elle figure dans Git, sans reformulation. Les situations et laboratoires sont des reconstitutions ou exemples nouveaux, jamais présentés comme originaux vérifiés. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/ASPIRATIONS_AND_GOALS.md) · [Spécification](../../specs/V0.15.md).

## Intention et situation de jeu
Un marin aspire à l'indépendance, doit payer ses dépenses et souhaite apprendre la navigation. Un chantier lui propose un contrat long.

## Discussion, choix et conséquences
Valeurs ≠ aspirations ≠ motivations ≠ objectifs ≠ plans ≠ activités. Plusieurs aspirations coexistantes, importance durable et urgence contextuelle, satisfaction et révision. Engagements réels, liberté du joueur, pas d'arbre de carrière imposé. Objectifs collectifs et individuels peuvent diverger.

## Laboratoire à reproduire
| Candidat | Importance | Urgence | Faisabilité |
| --- | ---: | ---: | --- |
| Travail rémunéré | 65 | 85 | Oui |
| Formation | 75 | 30 | Oui |
| Achat navire | 95 | 20 | Non (fonds) |
Varier trésorerie, urgence et disponibilité d'un formateur. Exemple pédagogique U=0,6×importance+0,4×urgence : 73 et 57 ; achat exclu de l'exécution faute de fonds, aspiration conservée. L'utilité réelle hérite du moteur commun, pas de pondération validée ici.

## Scénarios de recette
Deux aspirations simultanées ; objectif bloqué persiste ; révision après contrat ; abandon ne supprime pas obligations ; mission émerge d'un besoin réel ; même mécanisme joueur/PNJ.

## Référentiel validé intégral

# Aspirations et objectifs — atelier 2 de la v0.15

Statut : principes validés par Rémy ; modalités ci-dessous proposées pour réalisation. Voir [référentiel](NPC_AUTONOMY.md) et [spécification v0.15](../specs/V0.15.md). Aucune fonctionnalité n'est déclarée livrée ici.

## Principes validés (25)

- N2-01 Distinction entre valeurs, aspirations, motivations, objectifs, plans et actions
- N2-02 Aspirations variées ne se limitant pas à la richesse ou au pouvoir
- N2-03 Possibilité de poursuivre plusieurs aspirations simultanément
- N2-04 Aspirations pouvant apparaître et évoluer selon les expériences vécues
- N2-05 Distinction entre importance personnelle et urgence immédiate
- N2-06 Motivations dynamiques influencées par les besoins, le contexte et la personnalité
- N2-07 Absence de hiérarchie universelle rigide des motivations
- N2-08 Transformation des aspirations en objectifs concrets et réalisables
- N2-09 Objectifs intermédiaires avec dépendances et progression mesurable
- N2-10 Possibilité pour un objectif de contribuer à plusieurs aspirations sans double comptage
- N2-11 Ambition caractérisée par son intensité et son orientation
- N2-12 Possibilité d'être satisfait de sa situation sans rechercher une progression infinie
- N2-13 Objectifs pouvant être suspendus, abandonnés, remplacés ou accomplis
- N2-14 Inertie décisionnelle évitant les changements incessants d'objectifs
- N2-15 Prise en compte des engagements et responsabilités dans les décisions
- N2-16 Possibilité de rompre un engagement avec des conséquences réelles
- N2-17 Objectifs collectifs distincts des motivations individuelles
- N2-18 Objectifs facultatifs et personnalisables pour le personnage joueur
- N2-19 Assistance et délégation d'objectifs sans perte de liberté du joueur
- N2-20 Décisions fondées sur les connaissances réelles du personnage et non sur l'omniscience du moteur
- N2-21 Possibilité d'échec malgré une décision cohérente
- N2-22 Objectifs des PNJ comme sources potentielles de missions émergentes
- N2-23 Accomplissement sans création artificielle de monnaie, de ressources ou d'expérience
- N2-24 Système décisionnel fonctionnant sans dépendance obligatoire à une IA générative
- N2-25 Catalogue extensible d'objectifs avec mise en attente des aspirations non réalisables

## Modalités fonctionnelles et vision

Aspiration = orientation durable (indépendance, expertise, stabilité, exploration, relations, richesse, service à la communauté) et importance. Motivation = pression contextuelle ; objectif = prédicat mesurable, cible, échéance éventuelle, origine, dépendances, progression et statut. Un objectif partagé entre aspirations n'est exécuté qu'une fois. Les étapes sont dérivées des capacités disponibles, non d'une carrière scénarisée. Cycle envisagé/actif/suspendu/accompli/abandonné/remplacé ; suspension conserve progrès et raison, reprise sur changement pertinent ; accomplissement vérifié par résultat métier. Les besoins urgents peuvent interrompre sans effacer le projet. Un objectif inaccessible par fonctionnalité absente reste latent. Satisfaction et maintien de situation sont des résultats valides. Une rupture d'engagement conserve les dettes et conséquences prévues.

Catalogue initial : se ravitailler, se reposer, trouver un emploi, honorer un contrat, atteindre un niveau de compétence, épargner, rejoindre un port connu, livrer, réparer, approvisionner un établissement, observer un lieu. Aucun achat de navire autonome ou création d'entreprise requis. Objectifs du joueur facultatifs, modèles structurés exécutables, texte libre seulement aide-mémoire ; délégation exige mandat. L'accomplissement n'émet aucune prime ni XP ; effets émotionnels/relations distincts. Missions émergentes v0.18.


## Limites
Aucun test exécuté ; les paramètres proposés restent à calibrer. La présentation de chat intégrale n'a pas été retrouvée. Les règles et arbitrages du référentiel/spec priment.
