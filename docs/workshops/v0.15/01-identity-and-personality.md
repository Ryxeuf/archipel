# v0.15 — Atelier 01 : Identité et personnalité

**Archive reconstituée et enrichie**, pas transcription intégrale du chat. La liste numérotée du référentiel validé est reproduite telle qu'elle figure dans Git, sans reformulation. Les situations et laboratoires sont des reconstitutions ou exemples nouveaux, jamais présentés comme originaux vérifiés. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/IDENTITY_AND_PERSONALITY.md) · [Spécification](../../specs/V0.15.md).

## Intention et situation de jeu
Deux marins de compétence 40, l'un prudent et discipliné, l'autre curieux et audacieux, reçoivent une même proposition d'expédition. Leurs identités et compétences restent distinctes de leurs préférences.

## Discussion, choix et conséquences
Distinguer identité, apparence, origine, statut, profession, compétences, neuf axes comportementaux proposés, traits spécifiques, valeurs, émotions, humeur et habitudes. Une personne peut changer d'emploi sans changer d'identité ; le joueur actif n'est jamais forcé par sa personnalité. Préférer des traits contextuels à des classes et alignements.

## Laboratoire à reproduire
| Dimension | Marin A | Marin B |
| --- | ---: | ---: |
| Audace | 25 | 80 |
| Discipline | 80 | 45 |
| Curiosité | 35 | 85 |
| Navigation | 40 | 40 |
Varier les trois axes 0–100 et le risque perçu. Comparer les raisons de choix (prudence, intérêt, engagements), pas la faisabilité physique qui reste la même. Montrer connaissance réelle/perçue. Paramètres proposés : 9 axes, 0–4 traits, variation lente max 2 points/événement et 5/30 j selon spec ; ne pas cumuler un libellé et son axe.

## Scénarios de recette
Individualisation retire une personne et ses actifs de l'agrégat ; départ ne détruit pas identité ; compétence égale malgré traits différents ; joueur actif libre ; connaissance de personnalité acquise progressivement ; changement d'apparence sans effet métier.

## Référentiel validé intégral

# Identité et personnalité — atelier 1 de la v0.15

Statut : principes validés par Rémy ; modalités ci-dessous proposées pour réalisation. Voir [référentiel](NPC_AUTONOMY.md) et [spécification v0.15](../specs/V0.15.md). Aucune fonctionnalité n'est déclarée livrée ici.

## Principes validés (25)

- N1-01 Identité unique et persistante des personnages
- N1-02 Profession et statut social évolutifs, sans classes imposées
- N1-03 Génération déterministe et contextualisée des PNJ
- N1-04 Individualisation des habitants sans duplication de population ou de patrimoine
- N1-05 Identité conservée après le départ d'un équipage ou d'un établissement
- N1-06 Vieillissement configurable, potentiellement ralenti par rapport au calendrier économique
- N1-07 Personnalité composée de dimensions comportementales continues
- N1-08 Traits spécifiques complémentaires aux dimensions générales
- N1-09 Aucun cumul artificiel entre une dimension et son trait descriptif
- N1-10 Traits comportant des avantages ou des contreparties selon le contexte
- N1-11 Combinaisons de traits nuancées, sans alignement moral binaire
- N1-12 Valeurs personnelles distinctes de la personnalité
- N1-13 Compétences indépendantes du tempérament
- N1-14 Personnalité susceptible d'évoluer lentement selon les expériences vécues
- N1-15 Distinction entre émotions, humeur, habitudes et personnalité profonde
- N1-16 Personnalité initiale personnalisable pour le personnage joueur
- N1-17 Évolution possible de la personnalité du joueur selon ses comportements
- N1-18 Liberté de décision du joueur actif indépendamment de ses traits
- N1-19 Personnalité influençant l'autonomie du joueur absent dans les limites autorisées
- N1-20 Origine influençant le contexte et les connaissances, sans bonus permanent arbitraire
- N1-21 Apparence physique indépendante du métier et des compétences
- N1-22 Apparence et équipements modulaires et évolutifs
- N1-23 Connaissance progressive de la personnalité des autres personnages
- N1-24 Distinction entre personnalité réelle et perception par les autres
- N1-25 Personnalité influençant les décisions sans remplacer les contraintes économiques et les capacités

## Modalités fonctionnelles et vision

Identité stable, nom, origine, date de naissance, résidence, localisation actuelle, apparence, historique, compétences, patrimoine et engagements par références. Génération par graine + identifiant + contexte au moment de création, jamais au rendu. Individualisation atomique selon v0.14 : retrait d'un effectif, de son statut actif/affectation et de sa part de patrimoine, puis création du personnage avec ces mêmes ressources. Départ ou simulation distante ne désindividualisent pas. Les personnages préexistants sont raccordés sans nouveau prélèvement s'ils étaient déjà hors agrégat.

Proposition : neuf axes 0–100 (audace, ambition, sociabilité, discipline, altruisme, curiosité, maîtrise de soi, intégrité, résilience) ; les libellés de tendances sont dérivés sans effet supplémentaire. Traits spécifiques avec déclencheur et effet distincts : frugalité (préférence de dépense), perfectionnisme (préférence qualité/temps), superstition (interprétation), vindicte (persistance des offenses). Exclure les traits dupliquant directement un axe ; catalogue extensible, 0–4 traits initiaux à tester. Valeurs indépendantes (liberté, sécurité, richesse, honneur, connaissance, famille, aventure, justice, pouvoir, tradition). Pas de moralité globale ni bonus universel d'expérience. Évolution lente par événements significatifs et bornes de variation ; traits descriptifs recalculés, traits spécifiques acquis/perdus selon causes explicites. Le joueur peut personnaliser puis agir librement ; ses préférences ne sont pas un mandat d'autonomie. Le rendu utilise des références d'apparence indépendantes du métier ; G3 reste parallèle, ancien sprite conservé. Vieillissement effectif, généalogie et modularité graphique complète reportés.


## Limites
Aucun test exécuté ; les paramètres proposés restent à calibrer. La présentation de chat intégrale n'a pas été retrouvée. Les règles et arbitrages du référentiel/spec priment.
