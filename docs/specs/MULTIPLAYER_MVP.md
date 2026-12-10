# Recentrage MVP multijoueur — 10 décembre 2026

Demande utilisateur : « Avant de concevoir l'architecture serveur, je souhaite simplifier et prioriser les idées et chantiers pour avoir une version jouable, agréable, en multijoueur avant de partir sur les évolutions. Je souhaite avoir un jeu simple avec un minimum de profondeur avant d'en ajouter plus au fur et à mesure ».

Direction explicite : multijoueur avant approfondissement systémique. Les détails suivants sont des recommandations à valider. Les 75 ateliers et 309 tickets v0.15–20 sont conservés comme vision long terme. La qualification intégrale v0.20 ne constitue plus un prérequis automatique de la première alpha réduite.

## Boucle de jeu
Préparer équipage et vivres -> naviguer -> découvrir, commercer, récolter ou combattre des PNJ -> rentrer, vendre et améliorer -> repartir. Sans classes, points d'action ou LLM obligatoire. Un capitaine et un navire par joueur au départ (proposition), équipage PNJ. Monde partagé, positions observables, stocks et transactions communs, cartes individuelles. Jouable même avec peu de joueurs.

| Domaine | Alpha minimale proposée | Report |
| --- | --- | --- |
| Carte | Archipel initial borné, ports et îles explorables | Expansion ouverte, colonisation |
| Navigation | Cap manuel/automatique selon compétences, météo simple, retour sûr | Polaires détaillées, courants, marées |
| Économie | Cinq biens historiques, prix selon stock, transactions atomiques, réapprovisionnement explicite, quelques marchands PNJ | Entreprises, finance, fiscalité, démographie |
| Équipage | Recrutement, salaires/vivres, compétences, affectations et pratique | GOAP complet, personnalité, relations, santé avancée |
| Combat | Adversaires PNJ, confrontation simple, retraite et réparation | PvP hostile libre, abordage, capture, justice, mortalité |
| Factions | Identités prédéfinies, réputation locale si utile | Gouvernance et diplomatie |
| Missions | Contrats simples, livraison, exploration, patrouille, résultat et récompense uniques | Missions émergentes complexes, courrier physique |
| Navires | Trois profils historiques, fabrication et améliorations limitées | Éditeur de pont et stabilité détaillée |
| Multijoueur | Comptes, présence, échanges directs, marché commun, chat modérable, reconnexion | Flottes, compagnies et équipages multijoueurs |
| LAB | Inspection, journaux, horloge de test, snapshots, commandes auditées | Inspecteurs avancés et campagne complète |

Réapprovisionnement simplifié et primes scénarisées avec sources explicites, à remplacer progressivement par producteurs et commanditaires réels ; aucun double mécanisme concurrent. Piraterie PNJ facultative mais jouable. PvP hostile reporté, non supprimé. Aucune mort définitive. Cartographie et géographie persistantes, identité stable et propriété/garde distinctes. Conserver anciennes animations et HTML offline pour tests.

## Jalons proposés (pas de numéros de version imposés)
M0 : audit/stabilisation v0.13.1, suite verte, rythme et UX, noyau métier indépendant du rendu progressivement. Qualification DEV existante en parallèle, garde-fous maintenus.
M1 : vertical slice serveur, deux clients, identités, horloge commune, déplacements et présence filtrée, sauvegarde autoritaire, reconnexion. Concurrence et idempotence dès premier achat partagé ; aucun choix définitif de stack ici.
M2 : marchés/fret simples, PNJ marchands, missions répétables sans double paiement, équipage, exploration et progression navale, chat et échange direct.
M3 : pré-alpha sur invitations, sécurité anti-abus, administration minimale, restauration, charge, ergonomie mobile/bureau et reprise après perte ; 5–10 testeurs simultanés proposés, puis 10–30 selon mesures, pas de capacité garantie.
M4 : alpha jouable, v1.0 nom de jalon proposé ; ouverture progressive après recette et retours, corriger avant extension.
M5+ : enrichissements selon valeur et dépendances : économie réelle (v0.14), autonomie (v0.15), combat/PvP et reprise (v0.16), missions/information (v0.18), navires (v0.19), institutions (v0.17). Qualification v0.20 progressive par périmètre. Ordre thématique non ordre d'implémentation obligatoire : extraire prérequis communs, conserver DAG des tickets complets.

## Gate réduit alpha proposé
A0 Jouabilité : premier voyage, transaction et progression sans LAB ; objectifs à éprouver, première décision utile sous 5 min, première expédition sous 15 min, session 20–30 min avec résultat tangible.
A1 Autorité/intégrité : serveur valide état, droits, temps, argent et stocks ; achats concurrents, retry après réponse perdue, commandes falsifiées refusées, aucune fuite de données cachées.
A2 Persistance : redémarrage, reconnexion, restauration, aucune duplication ni perte d'acquis confirmés ; politique hors connexion explicite (proposition tâches simples autorisées, port sûr, pas de PvP hors ligne dans alpha, pas de téléportation depuis mer).
A3 Social : deux joueurs se voient si perceptibles, négocient ou échangent et influencent le même marché ; chat avec blocage/signalement et modération minimale, monde jouable seul.
A4 Continuité : retour/assistance et activité accessible sans paiement impossible, pas de blocage durable, risques/coûts explicites.
A5 Qualité/exploitation : non-régression, mobile/bureau, admin autorisé/audité, snapshots/restauration, charge réelle et latences mesurées, qualification DEV si agent utilisé. Tests ciblés, campagnes courtes puis 1/30 jours multi-graines sur périmètre économique ; budgets après baseline. Aucun des 225 runs de la qualification complète n'est automatiquement imposé à ce périmètre réduit. Tous gates requis reçus avant ouverture, aucun seuil acquis.

## Backlog de cadrage proposé
| ID | Travail | Dépendances | Critère |
| --- | --- | --- | --- |
| MVP-01 | Audit du prototype | — | État réel, tests, irritants |
| MVP-02 | Rythme et interface | 01 | Premier voyage compréhensible |
| MVP-03 | Frontières moteur/commandes | 01 | Règles hors rendu testables |
| MVP-04 | Conception serveur minimale | 03 | Autorité, stockage, réseau, droits et coût étudiés |
| MVP-05 | Comptes, monde et positions | 04 | Deux clients distincts, monde commun |
| MVP-06 | Persistance et reconnexion | 05 | Reprise après panne |
| MVP-07 | Marché partagé et concurrence | 06 | Achat atomique, retry, réapprovisionnement tracé |
| MVP-08 | Équipage, exploration, missions et progression | 07,02 | Boucle complète sans LAB |
| MVP-09 | Social et échanges | 07 | Interaction réelle, chat modérable |
| MVP-10 | Combat PNJ et continuité | 08 | Retraite, réparation, reprise |
| MVP-11 | LAB minimal et sécurité | 05,06 | Inspection, audit, sauvegarde, droits ; commencer avec 05 |
| MVP-12 | Recette pré-alpha | 08,09,10,11 | A0–A5, rapport réel |
| MVP-13 | Alpha progressive | 12 | Invitation et retours |

Alternatives rejetées comme stratégie recommandée : tout simuler avant réseau, simple démo réseau sans boucle, refonte complète anticipée. Choix encore à arbitrer : taille archipel, cadence et absence, PvP consentant éventuel, cible testeurs, chat, profondeur économique et progression. Aucun code ni test exécuté, aucun tag. Version documentée v0.13.1 inchangée. Tous arbitrages historiques conservés, simplifications et réactivations tracées.

## Ateliers de recentrage détaillés (proposés)

[Les cinq ateliers](../workshops/mvp-multiplayer/README.md) approfondissent le cadrage : parcours 30 min, périmètre P0/P1/P2/P3, rythme et absences, interaction/échange/PvE, réalisation M0–M4. Propositions nouvelles : tester cadence 30min/j et vitesse 15u/s séparément du rendu (modifie rapport distance/temps, recalibrage nécessaire), zone initiale bornée, routes partagées indépendantes des découvertes individuelles, trésors communs uniques et contrats personnels explicitement financés, échange direct atomique, pas de commerce offline répétitif, PvE avec engagement exclusif initial. Ces arbitrages ne sont pas validés ; ne pas les transformer en tickets Ready sans validation et audit. Les 13 tickets de cadrage et gates A0–A5 restent la base. Aucun test exécuté.
