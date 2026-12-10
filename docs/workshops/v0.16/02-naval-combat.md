# v0.16 — Atelier 02 : Combat naval tactique

**Archive reconstituée et enrichie**, pas transcription intégrale. Le référentiel Git est reproduit exactement ; il s'agit lui-même d'une synthèse thématique, non de la liste complète d'origine. Les laboratoires et situations sont reconstitués ou nouveaux. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/NAVAL_COMBAT.md) · [Spécification](../../specs/V0.16.md) · [Plan de recette](../../specs/V0.16_TEST_PLAN.md).

## Intention et situation
Deux navires déjà présents entrent dans une confrontation ; leurs positions, caps, vitesses et équipages restent ceux de la navigation.

## Mécanismes, discussion et arbitrages
Temps réel tactique partagé, pas d'arène ni AP, mouvements et inertie, ordres directs/assistés/délégués, tâches temporelles, aucune pause locale future multijoueur. Rester compatible avec la navigation commune.

## Laboratoire à reproduire
Distance initiale 240 unités, rapprochement relatif 24 unités/h dans une fixture fictive, portée opérationnelle 120 : premier contact de portée après 5 h si caps constants. Varier vitesse, cap, portée et ordres ; tracer distance et disponibilité des postes. Comparer ordre direct et ordre délégué, pas de calcul de dommages arbitraires.

## Scénarios de recette
Pas d'effet avant préconditions ; manœuvre interrompue conserve mouvement réel ; fuite possible ; absence d'AP ; sauvegarde en confrontation et reprise déterministe ; cadence de rendu sans influence.

## Référentiel validé conservé intégralement

# Temps et combat naval — atelier v0.16 n°2

Statut : conception validée le 9 décembre 2026 ; non implémentée. 46 principes recensés dans l'atelier. Synthèse normative regroupée par thème (pas transcription mot à mot). Les arbitrages de périmètre priment sur les propositions antérieures. Voir [spécification](../specs/V0.16.md) et [recette](../specs/V0.16_TEST_PLAN.md).

## 1. Règles et conséquences

Combat dans le monde persistant, continuité des positions, ressources, équipages et états. Horloge commune ; temps réel, logique, pas et rendu séparés ; déterminisme sans fréquence d'affichage, aucune durée imposée. Espace 2D continu, orientation, vitesse, encombrement, accélération, rotation et inertie, mêmes règles hors combat.

## 2. Règles et conséquences

Contrôle direct, assisté, délégué, autonome avec mêmes contraintes ; décision distincte de l'exécution, compétences sans suppression de liberté. Ordres persistants modifiables/révocables et mandats v0.15 ; tâches compatibles simultanées ; préparation, exécution, résolution, récupération ; interruption sans annulation des effets réalisés. Aucun point d'action ni avantage de clics ; réaction selon événements et contraintes. Contrôle détaillé facultatif.

## 3. Règles et conséquences

Objectifs autres que destruction, postures modifiant priorités non statistiques ; ordres conditionnels sur connaissances et autorisations. Équipage, besoins et disponibilité persistent, solo possible et avantages de tailles différents. Passage actif/délégué sans reset ; absence prudente sans attaque non autorisée.

## 4. Règles et conséquences

Pause globale solo/lab, jamais pause individuelle multijoueur ; interface mobile, vues maritime/tactique/pont même état, zoom sans révélation ; animations et postes conservés. Sauvegarde en combat, journal et replay ; PNJ mêmes règles, distant sans avantage ; résolution selon objectifs, conséquences persistantes ; multi-navires progressif ; laboratoire durées, déterminisme et performances.

## 5. Arbitrages

Arbitrage D : temps réel tactique, ordres persistants, pas fixes, horloge commune. Cadence historique 96 s/jour conservée pour tests ; 4 h/jour expérimental, aucune cadence définitive. Pas de ralentissement local. Durées de combat proposées en atelier non normatives.

## 6. Contrats et réalisation

Contrat : Ordre(id, émetteur, mandat, objectif, cible, conditions, priorité, état) ; Action(id, exécutants, réservations, progression, échéances, effets appliqués). Résolution atomique et identifiant d'événement ; cessation annule uniquement les actions encore interruptibles. Migration de la patrouille historique vers un scénario de régression financé, sans nouvelle prime créée.


## Limites
Les présentations et checklists intégrales originales n'ont pas été retrouvées. Aucun test exécuté ; les valeurs d'exemple ne sont pas des barèmes validés. Les arbitrages existants priment.
