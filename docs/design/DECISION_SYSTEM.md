# Intelligence décisionnelle — atelier 3 de la v0.15

Statut : principes validés par Rémy ; modalités ci-dessous proposées pour réalisation. Voir [référentiel](NPC_AUTONOMY.md) et [spécification v0.15](../specs/V0.15.md). Aucune fonctionnalité n'est déclarée livrée ici.

## Principes validés (32)

- N3-01 Architecture hybride associant Utility AI, planification orientée objectifs et machines à états
- N3-02 Cycle décisionnel séparant perception, évaluation, choix, planification, exécution et apprentissage
- N3-03 Séparation entre intérêt d'une activité et faisabilité
- N3-04 Contraintes métier strictes indépendantes des scores de motivation
- N3-05 Catalogue extensible d'actions génériques avec préconditions, effets attendus, coûts et durées
- N3-06 Possibilité de construire plusieurs plans pour un même objectif
- N3-07 Comparaison des plans selon coûts, durée, risques et préférences
- N3-08 Objectifs intermédiaires permettant de satisfaire les prérequis manquants
- N3-09 Adaptation des plans aux événements sans effacer les actions déjà réalisées
- N3-10 Exécution des actions par des états persistants
- N3-11 Réservation et libération cohérentes des ressources engagées
- N3-12 Interruptions dépendant de la nature des activités
- N3-13 Décisions stratégiques, tactiques, opérationnelles et réactives distinctes
- N3-14 Réévaluation selon des cycles et des événements significatifs
- N3-15 Inertie décisionnelle et coût de changement de plan
- N3-16 Mémorisation des échecs et conditions de nouvelle tentative
- N3-17 Prévention des boucles, oscillations et dépendances circulaires
- N3-18 Recherche de plans bornée pour maîtriser le coût de simulation
- N3-19 Décisions limitées aux connaissances réellement accessibles au personnage
- N3-20 Opportunités réelles, concurrentielles et non dupliquées
- N3-21 Moteur décisionnel commun à tous les métiers et personnages
- N3-22 Délégation par objectifs avec mandats, budgets et autorisations explicites
- N3-23 Distinction entre décisions individuelles et objectifs collectifs
- N3-24 Coordination des décisions selon les responsabilités et domaines d'autorité
- N3-25 Aléatoire déterministe limité aux situations pertinentes
- N3-26 Reproductibilité et persistance des décisions, plans et actions
- N3-27 Explications accessibles au joueur sans révélation artificielle des informations privées
- N3-28 Laboratoire décisionnel détaillé pour les tests et l'équilibrage
- N3-29 Niveaux de simulation adaptés à l'activité réelle des personnages
- N3-30 Aucune dépendance obligatoire à un LLM pour le fonctionnement du monde
- N3-31 LLM facultatif incapable de contourner les règles métier ou de modifier directement l'état du monde
- N3-32 Utilisation des mêmes opérations métier par les joueurs et les PNJ

## Modalités fonctionnelles et vision

Perception -> Utility AI (choix) -> planificateur orienté objectifs borné -> exécuteur persistant -> opérations métier autoritaires -> événements -> observation. Les modèles FSM/GOAP sont fonctionnels, pas un choix imposé de bibliothèque. Le planificateur ne lit que les connaissances et permissions de l'acteur, jamais les stocks distants réels ; le moteur revalide à l'exécution sans fuite. Chaque action décrit préconditions connues, effets attendus, durée, coût, risque, ressources, interruption et résultat. Actions initiales : observer, attendre, acheter, vendre, déposer, retirer, naviguer, récolter, produire, travailler, recruter, former, se nourrir, dormir, réparer, demander de l'aide. Préconditions physiques/financières/mandats strictes ; préférences pondérées seulement sur alternatives admissibles ou prérequis accessibles.

Recherche bornée et déterministe avec ensemble visité (état pertinent + objectif), cache invalidé par événement pertinent, coût de changement, maintien du plan courant si alternative marginale. En cas d'échec : code de motif, date, condition de reprise, temporisation progressive si cause inconnue ; aucun effet passé annulé. En attente/préparation/en cours/suspendu/terminé/échoué/annulé, réservation à l'engagement et libération unique, transactions atomiques non interruptibles. Un danger réel peut déclencher une réévaluation prioritaire, mais la solution de secours reste faisable. Horizon stratégique long, tactique régulier, opérationnel par échéance, réactif par événement. Tirage déterministe seulement à égalité ou alternatives proches, état RNG persisté ou clé événement. Pas de LLM obligatoire ; un éventuel LLM propose des intentions structurées, sans accès direct au moteur ni aux données privées.
