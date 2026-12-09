# Équipements, armement et consommables — atelier v0.16 n°3

Statut : conception validée le 9 décembre 2026 ; non implémentée. 49 principes recensés dans l'atelier. Synthèse normative regroupée par thème (pas transcription mot à mot). Les arbitrages de périmètre priment sur les propositions antérieures. Voir [spécification](../specs/V0.16.md) et [recette](../specs/V0.16_TEST_PLAN.md).

## 1. Règles et conséquences

Modèle commun offensif/défensif/utilitaire ; compromis non progression linéaire, navire non armé possible. Emplacements physiques modulaires compatibles, secteurs selon orientation et installation ; masse, encombrement, structure, personnel distincts. Installation de plusieurs équipements sans garantie d'usage simultané ; capacités réellement occupées.

## 2. Règles et conséquences

Munitions marchandises réelles par famille compatible, unités assemblées simplifiées ; production par ressources/temps, pas de réapprovisionnement gratuit. Disponible, réservé, préparé, consommé, perdu distincts. Activités temporelles et cycles propres ; interruption conserve consommations et effets, coordination selon disponibilités. Autorisation, résolution et conséquences distinctes ; paramètres fictifs et aléatoire déterministe. Compétence indépendante de qualité, pratique/formation, contraintes matérielles incontournables.

## 3. Règles et conséquences

Protection localisée, passive ou active, pas de bonus global ; équipements de sauvegarde/réparation avec moyens réels. Durabilité individuelle, usure causale, entretien préventif, réparation temporaire/complète, panne explicable ; qualité selon conception/matière/fabrication, pas de rareté couleur. Durable individualisé, consommable agrégé.

## 4. Règles et conséquences

Acquisition, transport, installation distincts ; temps et conditions compatibles, désinstallation conserve propriété/localisation. Configurations libres, politiques déléguées, réapprovisionnement par mandat, mêmes règles joueur/PNJ ; pertes/transferts sans duplication ; UI état et blocages, moteur indépendant des assets ; sauvegarde, laboratoire, introduction progressive.

## 5. Arbitrages

Arbitrages : emplacements modulaires compatibles, aménagement avancé v0.19 ; munitions assemblées par famille, production progressive, utilisation simplifiée.

## 6. Contrats et réalisation

Contrats : TypeEquipement, Instance(id, type, état, qualité, propriétaire, lieu), Emplacement(id, navire, compatibilité, capacités), LotConsommable. Recette et cycle abstraits ; consommation au point irréversible documenté. Débuter avec petit catalogue fictif, aucune statistique ou recette chiffrée définitivement validée.
