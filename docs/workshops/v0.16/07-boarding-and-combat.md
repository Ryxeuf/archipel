# v0.16 — Atelier 07 : Abordage et combat individuel

**Archive reconstituée et enrichie**, pas transcription intégrale. Le référentiel Git est reproduit exactement ; il s'agit lui-même d'une synthèse thématique, non de la liste complète d'origine. Les laboratoires et situations sont reconstitués ou nouveaux. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/BOARDING_AND_COMBAT.md) · [Spécification](../../specs/V0.16.md) · [Plan de recette](../../specs/V0.16_TEST_PLAN.md).

## Intention et situation
Deux espaces persistants, à bord de navires proches, sont reliés temporairement et des personnages peuvent passer de l'un à l'autre.

## Mécanismes, discussion et arbitrages
Combat et interaction génériques réutilisables à terre, liens physiques et transit temporel, occupation/accès/contrôle/propriété distincts, compétences et équipements réels ; négociation, retrait, évacuation et reddition. Aucun niveau global de puissance.

## Laboratoire à reproduire
Une liaison de fixture a capacité 2 personnes simultanées, quatre souhaitent traverser, durée 10 minutes logiques par lot : deux vagues au minimum si liaison stable. Varier capacité, distance, disponibilité ; visualiser présence dans chaque espace, transit, blocage et retour. Pas de téléportation ni règle de dommage nouvelle.

## Scénarios de recette
Liaison rompue interrompt transit selon règle, aucune personne dupliquée ; contrôle d'un espace ne transfère pas titre ; pacifique/hostile même opération de déplacement ; retrait et sauvegarde ; ancien rendu de secours.

## Référentiel validé conservé intégralement

# Abordage et confrontation individuelle — atelier v0.16 n°7

Statut : conception validée le 9 décembre 2026 ; non implémentée. 58 principes recensés dans l'atelier. Synthèse normative regroupée par thème (pas transcription mot à mot). Les arbitrages de périmètre priment sur les propositions antérieures. Voir [spécification](../specs/V0.16.md) et [recette](../specs/V0.16_TEST_PLAN.md).

## 1. Règles et conséquences

Moteur générique mer/terre, espaces persistants, plans/collisions/déplacements réutilisés ; navires gardent identité/état. Abordage selon conditions matérielles/environnementales/organisationnelles, pas automatique à proximité. Liaison temporaire générique, capacité/durée/accessibilité ; transfert physique sans téléportation, localisation unique y compris transit, poste d'origine libéré, interruption résolue explicitement.

## 2. Règles et conséquences

Groupes temporaires avec objectifs/responsabilités, pas de santé/puissance collective ; réévaluation du navire d'origine. Transfert pacifique/utilitaire/hostile, mêmes règles. Temps réel tactique, pas fixes, simultané, pas d'AP. Contrôle individuel/assisté/collectif/délégué/autonome, mêmes contraintes ; catalogue intentions v0.15, occupation/accessibilité, perception limitée.

## 3. Règles et conséquences

Capacités multidimensionnelles sans niveau global ; combat indépendant des compétences professionnelles, spécialisations progressives. Équipement personnel commun, patrimoine individuel distinct, emplacements compatibles, charge/encombrement. Résolution fictive déterministe, cycles temporels, interruption préserve effets, plusieurs personnages sans avantage linéaire.

## 4. Règles et conséquences

Santé/fatigue/capacités v0.15, jauge synthétique, psychologie contextualisée, assistance possible en conflit, relations selon faits vécus/connus. Présence/accès/contrôle/autorité/propriété distincts ; installation selon accès et moyens. Résolution par objectifs sans élimination obligatoire, négociation et retrait physique, solo, reprise de contrôle sans reset. Continuité animations, moteur sans assets définitifs, PNJ mêmes règles, distant sans biais, sauvegarde complète, mortalité selon atelier 10, inspection/administration tracée, terre progressivement.

## 5. Arbitrages

Arbitrages : déplacements physiques, liaisons et ordres collectifs automatisables ; temps réel tactique à horloge commune ; compétence générale initiale puis spécialisations. Terre complète différée.

## 6. Contrats et réalisation

Contrat : Espace(id, référentiel local), Liaison(id, extrémités, capacité, durée, état), Transit(id, personne/bien, origine, destination, progression), Groupe(id, membres, mandat, objectif). Rupture : chacun conserve son espace ou transit résolu en état de sauvegarde explicite ; pas de retour gratuit. Inventaire personnel minimal et équipement durable commun.


## Limites
Les présentations et checklists intégrales originales n'ont pas été retrouvées. Aucun test exécuté ; les valeurs d'exemple ne sont pas des barèmes validés. Les arbitrages existants priment.
