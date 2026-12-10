# Programme de conception — Architecture serveur persistante

Préparation du 10 décembre 2026, proposition à discuter après v0.20. Aucun backend ni stack définitive. La conception peut avancer en parallèle de la réalisation du prototype ; mise en production et alpha restent conditionnées aux gates. Préserver moteur commun et solo offline, aucun import automatique d'acquis solo dans monde partagé.

## Recommandation d'architecture à étudier
Commencer par comparer monolithe modulaire autoritaire et séparation processus simulation/API ; écarter microservices distribués comme prérequis. Une autorité logique par monde ou partition explicitement coordonnée, horloge serveur, commandes authentifiées et validées, transactions et événements causaux, projections filtrées. Persistance transactionnelle avec snapshots et journal/outbox si besoin ; comparer relationnel et alternatives sur contraintes réelles, pas d'event sourcing obligatoire. Client envoie intentions, reçoit résultats et vues autorisées ; rendu/prédiction facultative non autoritaire. Comparer HTTP et canal temps réel pour flux utiles, sans choisir protocole avant essais. Adapter noyau existant, éviter réécriture automatique. Multi-régions, sharding, workers distribués et scale horizontal seulement après mesures.

## Ateliers proposés
| N° | Sujet | Livrable attendu |
| --- | --- | --- |
| 1 | Architecture logique, frontières moteur/API/client | ADR comparatives, dépendances, prototype portable |
| 2 | Monde persistant, identité, partitionnement | Modèle d'autorité, IDs et génération déterministe |
| 3 | Horloge et ordonnanceur serveur | Cadence, pauses maintenance, reprise, absence réelle |
| 4 | Persistance, transactions et migrations | Schéma conceptuel, garanties, snapshots, journal, restaurations |
| 5 | Commandes, concurrence et idempotence | Protocole versionné, ordre, conflits, retry et atomicité |
| 6 | Synchronisation réseau et projections | Abonnements, deltas/snapshots, reconnect, filtres et débit |
| 7 | Comptes, authentification et autorisations | Identités, sessions, séparation joueur/observateur/GM/admin |
| 8 | Sécurité, intégrité et anti-triche | Modèle de menaces, validations serveur, rate limits, tests de fuite |
| 9 | Simulation distante et capacité | Profilage, budgets, modèle de charge et transitions LOD |
| 10 | Exploitation, LAB-09 et administration | Supervision, audit, sauvegardes, maintenance, alertes et accès |
| 11 | Déploiement, CI/CD et résilience | Environnements, rollback, migrations, SLO/RPO/RTO après étude |
| 12 | Alpha multijoueur et recette | Cohortes, concurrence réelle, parcours, limites et gate go/no-go |
| 13 | Consolidation et commit | ADR, spécifications, backlog, dépendances et tests |

## Gates proposés
S0 noyau portable reçu et prototype qualifié ; S1 environnement isolé avec persistance et reprise après panne ; S2 plusieurs clients et acteurs autonomes concurrents sans double effet ni fuite ; S3 charge et résilience mesurées, restauration testée, droits/admin et audit reçus ; S4 alpha limitée avec critères opérationnels et gameplay, rollback et support. Définir nombre de joueurs, charge, disponibilité, RPO/RTO et coût après benchmark ; pas de promesse de capacité. Les politiques d'identité, de création de monde, de modération, de sauvegardes solo et de continuité hors connexion doivent être décidées avant ouverture. Aucun choix de framework, DB ou hébergement imposé dans cette préparation.

## Recentrage du 10 décembre 2026

La conception serveur doit partir du [MVP multijoueur réduit](MULTIPLAYER_MVP.md), non de l'implémentation intégrale de v0.14–20. Le programme ci-dessus reste une réserve de sujets ; les gates S0–S4 devront être adaptés au périmètre alpha et à son gate A0–A5 proposé. Ne pas engager de choix de stack avant arbitrage du MVP.
