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
