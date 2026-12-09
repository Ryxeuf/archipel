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
