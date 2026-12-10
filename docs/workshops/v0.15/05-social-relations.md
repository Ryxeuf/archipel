# v0.15 — Atelier 05 : Relations et réputation

**Archive reconstituée et enrichie**, pas transcription intégrale du chat. La liste numérotée du référentiel validé est reproduite telle qu'elle figure dans Git, sans reformulation. Les situations et laboratoires sont des reconstitutions ou exemples nouveaux, jamais présentés comme originaux vérifiés. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/SOCIAL_RELATIONS.md) · [Spécification](../../specs/V0.15.md).

## Intention et situation de jeu
Un capitaine paie ses marins en retard mais vient en aide à un marchand. L'un des marins continue de respecter sa compétence sans lui faire confiance financièrement.

## Discussion, choix et conséquences
Relations directionnelles, multidimensionnelles et contextuelles ; confiance de compétence distincte d'intention, affection, respect, loyauté, familiarité, peur, gratitude, ressentiment, rivalité. Réputation sociale locale distincte de relation et notoriété. Pas de culpabilité collective ni amitié automatique.

## Laboratoire à reproduire
Exemple proposé : contrat respecté +6 confiance, impayé −15, uniquement observateurs concernés. Confiance initiale 50 -> 35 après impayé -> 41 après nouveau contrat respecté, sans effet automatique sur respect. Varier gravité, valeurs, répétitions et source. Afficher les axes séparés et les opinions contradictoires. Aucune valeur universelle de variation validée.

## Scénarios de recette
A apprécie B sans réciprocité ; témoin absent n'apprend pas événement ; répétition du même événement ne multiplie pas effet ; pardon après réparation possible ; réputation locale ne suit pas automatiquement ailleurs ; loyauté ne garantit pas obéissance.

## Référentiel validé intégral

# Relations et réputation — atelier 5 de la v0.15

Statut : principes validés par Rémy ; modalités ci-dessous proposées pour réalisation. Voir [référentiel](NPC_AUTONOMY.md) et [spécification v0.15](../specs/V0.15.md). Aucune fonctionnalité n'est déclarée livrée ici.

## Principes validés (36)

- N5-01 Relations sociales composées de plusieurs dimensions indépendantes
- N5-02 Relations directionnelles et potentiellement asymétriques
- N5-03 Distinction entre relations formelles et sentiments personnels
- N5-04 Possibilité de cumuler plusieurs types de relations entre deux personnages
- N5-05 Relations évoluant selon les interactions et événements vécus
- N5-06 Réactions relationnelles modulées par la personnalité et les valeurs
- N5-07 Importance variable des événements sociaux selon leur impact
- N5-08 Effets décroissants des interactions répétitives pour éviter le farming relationnel
- N5-09 Affinités naturelles sans amitié automatique fondée sur la similarité
- N5-10 Confiance spécialisée selon les domaines d'activité
- N5-11 Distinction entre confiance dans les compétences et confiance dans les intentions
- N5-12 Loyauté influencée par les engagements, les expériences, les relations et les conditions de vie
- N5-13 Loyautés multiples pouvant entrer en conflit
- N5-14 Distinction entre autorité, respect, obéissance, loyauté et crainte
- N5-15 Possibilité de contester ou refuser un ordre
- N5-16 Mutineries résultant de comportements et revendications collectives plutôt que d'un seuil unique
- N5-17 Rivalités professionnelles, commerciales et personnelles non nécessairement hostiles
- N5-18 Amitiés émergentes influençant réellement les comportements
- N5-19 Gratitude et services rendus mémorisés
- N5-20 Distinction entre dette morale, dette financière et engagement explicite
- N5-21 Possibilité de pardon, de réparation et de réconciliation
- N5-22 Réputation multidimensionnelle distincte des relations personnelles
- N5-23 Réputation locale et contextuelle plutôt qu'universelle
- N5-24 Distinction entre identité, reconnaissance, notoriété et réputation
- N5-25 Propagation de la réputation selon les témoins et la circulation réelle des informations
- N5-26 Jugements différents selon les valeurs et intérêts des observateurs
- N5-27 Relations influençant les décisions économiques, professionnelles et sociales
- N5-28 Recommandations et opportunités issues du réseau relationnel
- N5-29 Cohésion des équipages fondée notamment sur les relations entre leurs membres
- N5-30 Possibilité d'émergence de groupes sociaux informels
- N5-31 Liberté du joueur actif malgré les relations et sentiments simulés
- N5-32 Interface normale limitée aux relations et intentions effectivement connues
- N5-33 Évolution différenciée des relations en l'absence de contact
- N5-34 Conservation des relations après changement de profession, d'équipage ou de localité
- N5-35 Graphe relationnel creux et simulation principalement événementielle
- N5-36 Préservation de l'historique relationnel et prévention des exploitations mécaniques

## Modalités fonctionnelles et vision

Graphe creux orienté A->B, création lors d'une rencontre pertinente, dimensions proposées : affection, confiance, respect, loyauté, familiarité, crainte, gratitude, ressentiment, rivalité (0–100 ; absence de preuve distincte du jugement négatif). Confiance spécialisée par domaine (navigation, finances, confidentialité, engagements) et distinction aptitude perçue/intention. Liens formels issus des contrats/fonctions, jamais déduits d'un sentiment. Événement observé/rapporté avec id unique, importance, contexte et réaction individuelle ; effet plafonné, rendements décroissants par répétition, pas de double effet d'un événement rechargé. Affinités modulent les premières impressions, pas d'amitié automatique. Vieillissement différencié sans remise à zéro ; un pardon ne supprime pas dette ou fait historique. Loyauté envers personne ou organisation, attachement distinct de conformité contractuelle. Refus et négociation possibles, limites métier absolues. Aucune faveur ne prélève un actif sans consentement.

Réputation = synthèse locale des témoignages connus (fiabilité, compétence, honnêteté, générosité, dangerosité, autorité reconnue, notoriété, influence). Pas de diffusion automatique ni révélation d'identité. Le joueur consulte perceptions communiquées, pas les états privés ; confiance déclarée et mandat restent explicites. Cohésion découle de coopération, conflits et réseau, sans multiplicateur global. v0.15 : liens, événements, confiance professionnelle, loyauté, recommandations simples, réputation locale limitée, négociation et griefs ; factions/sanctions v0.17, mutinerie complète et tromperie avancée reportées.


## Limites
Aucun test exécuté ; les paramètres proposés restent à calibrer. La présentation de chat intégrale n'a pas été retrouvée. Les règles et arbitrages du référentiel/spec priment.
