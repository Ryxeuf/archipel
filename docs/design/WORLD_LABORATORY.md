# Laboratoire et administration du monde

Extension du chantier LAB-00 à LAB-09 de [ROADMAP](../ROADMAP.md), pas de second moteur. Validé : chantier transversal dès premier lot, observation complète distincte des capacités joueur, expérimentations isolées par défaut. Les outils exposent seulement les règles réellement disponibles.

## Modes
Joueur : projection filtrée par connaissance, droits et mandats. Observateur : vue complète en lecture seule, aucun changement de monde par ouverture d'inspecteur. Laboratoire : fork isolé et exécution de scénarios. Administration : intervention explicite, confirmation destructive, audit. Les deux derniers peuvent partager l'interface. Sur serveur futur autorisation côté serveur, pas seulement UI.

## Fonctions et lots
| Référence existante | Extension v0.16 |
| --- | --- |
| LAB-00/01 | moteur sans rendu, horloge/pas, pause globale, avance durée ou prochain événement avec borne, annulation, snapshot/fork, import/export, replay |
| LAB-02 | carte omnisciente, filtres, trajectoires, vent/météo réelle vs connue, rencontres, navires et épaves |
| LAB-03 | provenance, garde/titre, stocks/réservations, charges et distributions, conservation comptable |
| LAB-04/06 | scénarios perturbés, avarie, indisponibilité, liaison rompue, pénurie, météo, accord, prise, secours ; interventions contrôlées |
| LAB-05 | candidats décisionnels, scores et contributions, connaissance utilisée, contraintes, plan, mandat, échecs et historique |
| LAB-07 | inspecteurs combat, équipement, équipage, abordage, accords, garde, blessures, soins, succession opérationnelle ; livrés avec domaine |
| LAB-08 | avancer dès v0.16 le sous-ensemble nécessaire : campagnes headless multi-graines, comparaison et invariants ; finalisation v0.20 |
| LAB-09 | serveur futur, hors v0.16 |

## Contrats de manipulation
Commandes normales passent par règles ; perturbation expérimentale respecte son schéma ; correction administrative exceptionnelle distingue avant/après, acteur, motif, temps logique, id, configuration. Tout apport/retrait de biens ou monnaie journalisé comme source/puits administratif ; jamais comme production naturelle. Fork conserve état initial, seed et version ; original inchangé. Pas de mutation pendant lecture. Export scénario et résultat avec empreinte, version, paramètres, graines, événements, mesures, erreurs et limites. Pas de changement silencieux de paramètres d'une partie existante : nouvelle config initiale, fork ou migration explicite.

## Observatoire
Économie : prix, stocks, flux, trésoreries, pénuries, marge par activité, concentration et reconversions. Maritime : trafic, durées, pertes, poursuites, abandons, accords, prises, épaves, disponibilité des installations. Humain : tâches bloquées, fatigue, blessures, temps de récupération, captivité, sauvetage et reprise. Technique : durée de pas (distribution, pas seulement moyenne), mémoire, taille sauvegarde, nombre d'événements, violations, hash/rejeu. Distinguer alerte d'équilibrage et invariant bloquant ; seuils fondés sur mesures réelles.
Inspecteurs affichent état, origine causale, dépendances, réservations, échéances et accès ; filtre et chronologie. Exposer données privées seulement au laboratoire. Toute nouvelle mécanique doit apporter inspection, scénario, invariants et critères de recette avant livraison.

## Recette
Observer sans mutation ; cloner, injecter événement et vérifier original ; arrêter au prochain événement avec limite ; comparer même graine/config/entrées à plusieurs cadences et sans rendu ; rejouer depuis snapshot ; identifier une violation artificiellement injectée dans une fixture isolée ; vérifier qu'une commande joueur ne peut invoquer une opération admin via interface normale. Aucune campagne n'est déclarée réussie avant exécution. Les outils du chat étaient des maquettes fictives.


## Extension v0.17 — monde institutionnel (non livrée)

Conserver LAB-00 à 09 et les fonctions v0.16 ; extension par domaine selon [spécification](../specs/V0.17.md) et [backlog](../specs/V0.17_BACKLOG.md). K01/K02 démarrent dès A/E, inspection et tests dans chaque ticket. Aucune commande disponible pour une règle non implémentée.

| Lot | Inspecteurs / mesures | Scénarios expérimentaux |
| --- | --- | --- |
| A | identité réelle/supposée, reconnaissance, opinions et réputation | erreur d'identification, correction différée |
| B | membres, droits, mandats, votes, actifs/dettes | révocation, fondation, fusion/scission |
| C | relations, messages, clauses, obligations, conflits | traité, alliance conditionnelle, paix |
| D | carte réelle/connue, juridictions, règles historiques, qualifications | conflit de compétences, changement administratif |
| E | événements, perceptions, provenance, assertions, preuves, dossiers | source commune, contradiction, erreur et rétractation |
| F | patrouilles, couverture, disponibilités, avis, contrôle et délais | réduction budget, indisponibilité, incident |
| G | garde, capacités, besoins, procédure, sanctions, recours, anti-blocage | saturation, erreur judiciaire, remboursement, reprise |
| H | mandats, primes, réservations, attribution, paiements, prises | révocation en mer, concurrence, partage et défaut |
| I | flux, provenance, réserves, douanes, obligations et restrictions | embargo, taxe, pénurie, double réservation |
| J | capacités, dépendances, légitimité, revendications, chroniques | succession, réforme, déclin, dissolution |
| K | replay, campagnes, performance, migration, invariants | mêmes entrées à plusieurs cadences et sans rendu |

Interface commune : recherche, filtres, suivi d'entité, état brut et projection connue, graphe causal, droits et réservations, historique, échéances, décisions candidates, contraintes et raisons. Vue lecture seule sans mutation. Expérience sur fork avec configuration/seed/version/snapshot, événement injecté via commande typée, résultat et export JSON/CSV ; action admin sur original explicitement confirmée et auditée (acteur, date, motif, avant/après, source/puits). Ne pas confondre injection expérimentale et événement naturel ; ne pas neutraliser invariants. Pas d'accès aux informations cachées en mode joueur ni via API de projection/erreurs.

LAB-08 : 12 profils proposés x 3 graines x 4 durées (1/30/90/365 j), campagnes 1825 j exploratoires, comparaisons continue/segmentée/sauvegarde/reprise/headless. Export versions, paramètres, hashes, événements, violations, métriques CPU/mémoire/latences/taille ; distinguer mesures d'équilibrage et invariants bloquants. Seuils de performance et continuité anti-blocage à définir avant réception sur mesures. Voir [plan de recette](../specs/V0.17_TEST_PLAN.md). Aucun test exécuté par cette consolidation.

## Extension v0.18 — missions et circulation de l'information (non livrée)

Conserver LAB-00–09 et extensions précédentes. [Spécification](../specs/V0.18.md), [backlog](../specs/V0.18_BACKLOG.md). L01/02 transversaux dès A/G, instrumentation avec chaque ticket.
| Lot | Inspecteurs / mesures | Expérience isolée |
| --- | --- | --- |
| A | besoin réel/perçu, prévisions datées, causes, couverture et stratégies | retard livraison, pénurie, besoin non financé |
| B | offres/versions/candidatures, engagements et contributions | acceptations concurrentes, expiration, retrait |
| C | fonds libres/réservés, droits, paiements et dettes | défaut, partage, reprise après paiement partiel |
| D | lots, capacité par segment, garde et trajet | avarie, dépôt, remise partielle |
| E | zone connue/couverte, observations, rapport, secours | recherche négative, disparition, assistance |
| F | tâches, moyens, durée, qualité et réception | indisponibilité, interruption réparation |
| G | carte réelle/connue, assertions, racines et fraîcheur | rumeur contradictoire, correction différée |
| H | réseau réel/connu, files, gardes, tentatives et statuts | rupture de relais, perte, relance et accusé |
| I | offre, contenu accessible, support, licences, transactions | vente contestée, copie et partage |
| J | candidats, utilité, contraintes, mandats, tâches et retries | absence, révocation, replanification |
| K | projection joueur, journal et notifications | comparaison état réel/connu, tests de fuite |
| L | hashes, invariants, migration, performance | replay, campagnes headless |

Commandes typées (uniquement si règle implémentée) : avancer jusqu'à échéance ou événement borné, suspendre une liaison, modifier demande/stock par opération justifiée, rendre prestataire indisponible, simuler incident, injecter assertion ou correction avec provenance, tester concurrence et interruption avant/après effet. Lecture seule sans mutation ; fork isolé par défaut ; intervention originale confirmée et auditée, apports/retraits explicitement sources/puits. Pas de modification cachée du monde ni invention de preuve en mode normal. Comparer les projections sans exposer la vérité au joueur.
LAB-08 : 12 profils x 3 graines x 4 durées = 144 exécutions, 17496 jours logiques avant variantes ; 1825 exploratoires. Mesurer besoins non satisfaits, latence, charges, garde, réservations, paiements, répétitions, corrections, croissance des graphes, CPU/mémoire/taille/latences. Export JSON/CSV avec version, seed, config, snapshot, commandes, journal, hashes et violations. Seuils fondés sur mesures ; aucune proportion de missions imposée. [Recette](../specs/V0.18_TEST_PLAN.md). Aucun test exécuté.

## Extension v0.19 — navires (non livrée)

LAB-00–09 conservés ; L01/02 dès A. [Recette](../specs/V0.19_TEST_PLAN.md).

| Inspecteur | Mesures et expériences |
| --- | --- |
| Coque et plan | Identité, interfaces, comparaison profils et contraintes |
| Navigation | Polaires, charge, vent, temps, coûts, manœuvres |
| Masse/volume | Références uniques, moments, surcharge après avarie |
| Espaces | Grille, empreinte, accès, graphe et occupation, rotation |
| Stations | Capacités, disponibilité, tâches, affectations |
| Stockage | Lots, garde, réservations, manutention, places humaines |
| Habitation | Couchettes, quarts, repos, besoins et confort |
| Intégrité | Avaries, modules, état, travaux et intrants |
| Chantiers | Plans, devis, étapes, fonds, dépôts, réception |
| Transformation | Contraintes futures, droits tiers, patrimoine |
| Graphisme | Manifestes, ancrages, fallback, comparaison hash métier |
| Autonomie | Candidats, contraintes, mandats et coûts |

Éditeur de plan en lecture/aperçu sans mutation ; expérimentations sur fork (placement, charge, avarie, interruption, transformation et comparaison A/B), original seulement commande admin confirmée auditée. Aucun bien créé silencieusement. Export version/seed/config/snapshot/commandes/hash/mesures. 144 exécutions, 17496 jours logiques hors variantes ; 1825 exploratoire. Seuils après mesures, aucune dominance ou égalité forcée. Aucun test exécuté.

## Finalisation cible v0.20 (non livrée)

LAB-00–08 requis pour qualification, LAB-09 reste phase serveur. [Spécification](../specs/V0.20.md), [recette](../specs/V0.20_TEST_PLAN.md). J01 transversal ; inspecteurs antérieurs conservés. Catalogue de capacités réelles et commandes typées, aucun bouton pour règle non implémentée. Mode joueur filtré, observateur lecture seule, expérience sur fork par défaut, administration autorisée et auditée. Pause/pas/avance bornée/événement suivant, annulation à frontière sûre, point d'arrêt sur invariant. Recherche ID, graphe causal, diff état brut/projection, état avant/après, suivi de réservations, tâches et échéances. Comparateur interversion avec migration explicite, manifestes reproductibles JSON/CSV, premier événement divergent, exports filtrés hors laboratoire.

Matrice 18 profils x3 graines x4 durées =216 exécutions, 26244 jours logiques ; 9 exploratoires de 1825 jours, 16425 supplémentaires. Total 225/42669 hors variantes. Comparaisons continu/segmenté/reprise/headless/rendu à même modèle ; LOD distinct, invariants et effets essentiels, écarts approuvés. Métriques p50/p95/p99/max, débit logique, mémoire, taille, croissance des graphes, transitions, coûts, stocks, besoins, temps sans choix significatif et reprise. Seuils fondés sur baseline et validés avant recette, aucune mesure inventée. Tests négatifs injectés exclusivement dans fixtures isolées ; diagnostic et arrêt sur invariant. Rapport PASS/FAIL/BLOCKED/NOT RUN avec preuves, pas de gate serveur avant qualification. Aucun test exécuté.
