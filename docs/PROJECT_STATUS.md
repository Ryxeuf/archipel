# État du projet — v0.13.1

> Archive chronologique. Pour reprendre le jeu, lire [État M2](PROJECT_STATE.md).

Le témoin graphique du pont affiche les sprites de la Table des cartes, de la réserve, de l’établi et des couchettes avec `?art=pilot01` ou `?art=pilot02`. Les sauvegardes utilisent toujours le format v10. [Recette du pont](TEST_GRAPHICS_G2.md).

## Conception économique (8 décembre 2026)

Les 134 principes des sept ateliers sont validés. [Référentiel de conception](design/ECONOMY.md), [spécification v0.14](specs/V0.14.md) et [roadmap](ROADMAP.md). Aucun changement du jeu ni de sauvegarde : la version livrée reste v0.13.1. Les règles futures et paramètres de test ne constituent pas une recette exécutée.

## Conception humaine v0.15 (non livrée)

Les neuf ateliers sont validés : 307 principes, plus arbitrage incapacité temporaire sans mortalité définitive en v0.15. Total de 441 principes recensés avec la v0.14. [Référentiel](design/NPC_AUTONOMY.md), [spécification](specs/V0.15.md), [backlog de 43 tickets](specs/V0.15_BACKLOG.md). La réalisation dépend de la recette v0.14, encore non implémentée sur main au moment de ce commit. Aucun développement ni test du jeu exécuté pour cette consolidation ; version jouable v0.13.1, sauvegarde v10 inchangée. Les coefficients et fixtures sont des propositions.

## Conception maritime v0.16 (9 décembre 2026, non livrée)

Onze ateliers validés : 634 principes, soit 1 075 depuis v0.14. [Référentiel](design/MARITIME_WORLD.md), [spécification](specs/V0.16.md), [53 tickets documentaires](specs/V0.16_BACKLOG.md), [plan de recette](specs/V0.16_TEST_PLAN.md), [laboratoire](design/WORLD_LABORATORY.md). Dépend de v0.14 puis v0.15 reçues. Aucun code, nouvelle version, format de sauvegarde ni test de jeu modifié par cette consolidation. Les maquettes et paramètres sont des propositions non mesurées. Prochaine réalisation : socle v0.14 avec LAB-00/01, puis v0.15 avant intégration v0.16.

## Conception institutionnelle v0.17 (10 décembre 2026, non livrée)

Douze ateliers validés. [Référentiel](design/INSTITUTIONAL_WORLD.md), [spécification](specs/V0.17.md), [60 tickets documentaires](specs/V0.17_BACKLOG.md), [87 scénarios de recette](specs/V0.17_TEST_PLAN.md), [laboratoire](design/WORLD_LABORATORY.md). Dépend des versions v0.14–16 reçues. Version jouable documentée v0.13.1, sauvegarde v10 inchangées ; aucune modification de code ni test de jeu dans cette consolidation. Les synthèses sont thématiques et non une transcription exhaustive des cases cochées ; seuils techniques et anti-blocage à préciser avant recette. Prochaine conception : [v0.18](specs/V0.18_DESIGN_PLAN.md). Prochaine réalisation : socle v0.14 et LAB, sous réserve de qualification DEV conformément à la roadmap.

## Conception missions et information v0.18 (10 décembre 2026, non livrée)

Douze ateliers consolidés : atelier 1 validé, ateliers 2–12 approfondis sous validation globale, sans validation individuelle ligne à ligne. [Référentiel](design/EMERGENT_MISSIONS.md), [spécification](specs/V0.18.md), [62 tickets documentaires](specs/V0.18_BACKLOG.md), [100 scénarios](specs/V0.18_TEST_PLAN.md), [laboratoire](design/WORLD_LABORATORY.md). Dépend des versions v0.14–17 reçues. Version jouable documentée v0.13.1 et sauvegarde v10 inchangées ; aucun code ni test de jeu modifié. Fixtures, paramètres et seuils techniques proposés/non mesurés. Prochaine conception : [v0.19](specs/V0.19_DESIGN_PLAN.md). Prochaine réalisation : socle v0.14 et LAB sous réserve de qualification DEV.

## Référence v0.13

Le prototype solo hors ligne rassemble la navigation, le commerce, les missions, l’équipage, les aventures, le combat et la construction. Le journal des missions suit les activités en cours. Les sauvegardes v0.12 sont reprises en v10 et le démarrage essaie une sauvegarde antérieure lorsqu’une clé récente est illisible.

## Périmètre de la v0.13

- La partie utilise un emplacement local par navigateur. La récupération dépend de la présence d’une version locale encore lisible. L’export JSON reste disponible et la vérification mobile utilise Chromium en émulation tactile.
- La phase suivante porte sur la v0.14 du prototype économique, avant l’architecture serveur persistante. [Vérifications de la v0.13](TEST_REPORT_V0.13.md).

## Référence v0.12

L’atelier du pont fabrique les pièces nécessaires aux deux nouveaux modèles de coque. Un chantier suit une commande à la fois et le capitaine choisit quand l’installer. La cale et la vitesse reflètent le modèle monté. Les parties v0.11 sont reprises en v9.

## Périmètre de la v0.12

- Les modèles partagent les aménagements et la représentation du pont de L’Éclaireur. La construction concerne le navire du capitaine et les pièces restent à bord.
- Les vérifications mobiles utilisent l’émulation Chromium. [Vérifications de la v0.12](TEST_REPORT_V0.12.md).

## Référence v0.11

La Patrouille des Brisants est accessible depuis Port-Libre. Le combat est facultatif. La progression, les dommages et le règlement de la prime font partie de la sauvegarde v8.

## Périmètre de la v0.11

- Un contrat de patrouille par partie, avec un affrontement à tours et trois issues. L’abordage, la réputation et les attaques contre le trafic commercial restent hors de cette boucle.
- Le jeu reste autonome et le contrôle mobile utilise l’émulation Chromium. [Vérifications de la v0.11](TEST_REPORT_V0.11.md).

## Référence v0.10

La piste **Le dernier fanal** relie Port-Libre à une épave puis à un coffre sur une île. Le journal et la carte accompagnent la traversée. Deux rencontres permettent d’échanger en mer. La météo détermine la vitesse du joueur et entre dans la prévision d’expédition. Les sauvegardes v0.9.2 sont reprises en v7.

## Limites de la v0.10

- La version propose une chasse au trésor et deux rencontres uniques par partie. Le bulletin météorologique est commun aux eaux traversées dans le prototype et n’inflige pas de dégâts. Le trafic marchand autonome conserve sa propre vitesse.
- Les prévisions avancées supposent que les escales n’ajoutent aucun temps d’attente. La météo réelle dépend de l’heure à laquelle le capitaine repart.
- La vérification mobile est effectuée en émulation Chromium. [Vérifications de la v0.10](TEST_REPORT_V0.10.md).

## Référence v0.9.2

Le capitaine et ses marins apprennent les cinq compétences par la pratique. À quai, ils peuvent former un binôme disponible pour transmettre un métier. Les niveaux débloquent les capacités de navigation et de récolte lorsque les conditions du registre sont réunies. Les sauvegardes v0.9.1 sont reprises en v6. Les affectations et les leçons en cours voyagent aussi dans l’export JSON.

## Limites de la v0.9.2

- La formation propose une leçon individuelle à quai. La pratique des PNJ marchands conserve son rôle dans le trafic et leurs compétences restent fixées à la génération, sans progression simulée hors équipage.
- Les caps manuels, les cours et les travaux partagent la cadence de jeu existante. Les tests de parcours avancent parfois l’horloge pour reproduire des heures de jeu en quelques secondes.
- Le contrôle mobile porte sur l’émulation Chromium. [Vérifications de la v0.9.2](TEST_REPORT_V0.9.2.md).

## Référence v0.9.1

Le capitaine a ses propres compétences. Le cap automatique, l’édition des escales et les prévisions avancées utilisent un registre partagé de capacités. Une action peut être déléguée à un marin qualifié au poste de navigation. Les capitaines marchands utilisent également le registre pour leur départ. La navigation manuelle, le relèvement de mission, la carte globale depuis le pont et le retour à Port-Libre restent accessibles à un capitaine novice.

Les sauvegardes v0.9 reprennent l’état de l’expédition, les découvertes et les données économiques. La migration donne 60 en Navigation aux capitaines d’anciennes parties qui n’ont pas encore de valeur enregistrée. Les nouvelles parties commencent à 15.

## Périmètre et limites de la v0.9.1

- Les nouvelles capacités portent sur la navigation. L’apprentissage du capitaine, la transmission des compétences et l’extension aux autres postes sont prévus en v0.9.2.
- La Table des cartes est intégrée au pont. La vérification d’équipement est disponible dans le registre. Aucun module de navigation amovible n’est proposé dans cette version.
- Les caps manuels se tracent par segments de 240 unités maximum. Les itinéraires programmés suivent les mêmes traversées directes que les versions précédentes.
- Les tests mobiles utilisent l’émulation Chromium. Le détail des vérifications figure dans le [rapport v0.9.1](TEST_REPORT_V0.9.1.md).

## Référence v0.9

Les comptoirs ont des profils de production et de besoins déterministes. Les liaisons régionales se déploient à mesure que le joueur découvre les comptoirs. Leurs marchands prélèvent les marchandises au départ et les ajoutent à l’inventaire réel du port à l’arrivée. Le carnet des marchés mémorise les cotations constatées par le capitaine.

## Limites de la v0.9

- Le réseau régional est local aux comptoirs découverts. Les ports non sondés peuvent recevoir des navires sur les liaisons déjà ouvertes et leurs noms restent à découvrir.
- Les prix relevés sont des instantanés. Les stocks et les prix courants se consultent sur place.
- Les liaisons relient des paires de marchés et suivent une route directe. Les aventures, les épaves, la météo et les rencontres relèvent de la v0.10.
- Les mesures mobiles utilisent une émulation Chromium. Voir [le rapport de tests v0.9](TEST_REPORT_V0.9.md).

## Référence v0.8

La version jouable couvre l’acceptation d’une mission maritime à Port-Libre, l’acquisition des marchandises, la préparation à la Table des cartes, la navigation avec escales, la livraison et le retour. Le prototype fonctionne hors ligne avec le même pont, les mêmes services portuaires et le mode laboratoire.

## Limites de cette itération

- Le catalogue contient un contrat longue distance et le journal sait représenter plusieurs missions actives. Les missions d’exploration, d’escorte et les autres types restent dans la feuille de route.
- Dans la référence v0.8, les itinéraires sont des lignes droites entre lieux connus, avec des besoins simples et un trafic autonome autour des trois ports du pacte.
- Le calcul de préparation dépend des hypothèses affichées, notamment la phase de la prochaine heure de jeu et les opérations aux escales. Un séjour réel à quai modifie les stocks, le temps et l’économie.
- Les données sont locales au navigateur. Les vérifications mobiles utilisent les dimensions et interactions émulées par Chromium.
- Les premiers niveaux disposent d’assez de vivres pour une expédition en équipage réduit. L’équilibrage accéléré documente les écarts entre configurations dans le [rapport des tests](TEST_REPORT.md).

## Corrections pendant la vérification

- Un comptoir encore inconnu sort du cap et des étapes préparées après l’abandon de la dernière mission qui le désignait.
- La préparation ouverte depuis une mission reprend son comptoir. Les états d’escale et d’arrivée restent lisibles et le focus suit l’étape réordonnée au clavier.
- La prévision d’entretien signale si les réparations peuvent consommer le bois qui manque ensuite à la livraison.

## Références

- [Fichier jouable](../index.html)
- [Feuille de route](ROADMAP.md)
- [Règles et paramètres](GAME_RULES.md)
- [Rapport des tests](TEST_REPORT.md)

## Pilote graphique G0/G1 en cours

Huit PNG préparés, dont quatre visibles à Port-Libre et sur l’île des Brumes avec `?art=pilot01`. Recette Chromium réussie hors ligne sur ordinateur et mobile simulé. La recette du mobilier sur le pont figure dans le rapport G2. [Rapport, captures et commandes](TEST_GRAPHICS_G0.md).


## Archives et traçabilité de conception

[Archives détaillées des ateliers](workshops/README.md) et [historique des premières versions](workshops/EARLY_HISTORY.md). Les 51 ateliers v0.14–v0.18 sont archivés, avec statut de provenance explicite ; les onze ateliers v0.18 restants sont approfondis sous validation globale. Toute idée, décision et modification doit désormais être documentée, commitée et versionnée au fil de l'eau conformément à [AGENTS.md](../AGENTS.md). Aucun changement du code ou de la version jouable par cette opération.

## Conception v0.19 (10 décembre 2026, non livrée)

Douze ateliers sous validation globale, [référentiel](design/SHIP_CUSTOMIZATION.md), [spécification](specs/V0.19.md), [42 tickets](specs/V0.19_BACKLOG.md), [82 scénarios](specs/V0.19_TEST_PLAN.md). Version jouable documentée v0.13.1/sauvegarde v10 inchangées. Aucun code ni test de jeu. Prochaine conception : [v0.20](specs/V0.20_DESIGN_PLAN.md). Réalisation : v0.14 et LAB, selon qualification DEV. Archives : 63 ateliers v0.14–19 ; détails nouveaux délégués, paramètres non mesurés.

## Conception v0.20 (10 décembre 2026, non livrée)

Douze ateliers sous validation globale, [référentiel](design/WORLD_QUALIFICATION.md), [spécification](specs/V0.20.md), [49 tickets](specs/V0.20_BACKLOG.md), [118 scénarios](specs/V0.20_TEST_PLAN.md). Conception v0.14–20 documentée, 75 ateliers archivés. Version jouable documentée v0.13.1/sauvegarde v10 inchangées ; aucune implémentation ou recette acquise par ce commit. Prochaine réalisation : v0.14 et LAB sous réserve de qualification DEV ; prochaine conception : [architecture serveur](specs/SERVER_DESIGN_PLAN.md), sans stack imposée. Gate serveur NO-GO tant que preuves G0–G6 absentes. Paramètres, seuils et mesures non acquis.

## Recentrage MVP multijoueur (10 décembre 2026)

Direction utilisateur : livrer un jeu simple et agréable en multijoueur avant enrichissements. [Périmètre proposé et jalons](specs/MULTIPLAYER_MVP.md). Les 75 ateliers et les 309 tickets existants sont conservés ; la qualification intégrale v0.20 n'est plus un prérequis automatique de la première alpha. Détails et gate réduit proposés à arbitrer. Aucun code ni test exécuté ; version documentée v0.13.1 inchangée.

## Ateliers de recentrage MVP (10 décembre 2026)

[Cinq ateliers proposés](workshops/mvp-multiplayer/README.md), en complément des 75 ateliers historiques. Validation des arbitrages encore attendue ; aucune implémentation, recette ni stack serveur choisie. Version documentée v0.13.1 inchangée.

## DevPilot — préparation de la recette générique B03 (15 décembre 2026)

Ajout d'une vérification de la magnitude absolue des coordonnées manuelles pour éviter les erreurs de calcul à cause de valeurs au-delà de Number.MAX_SAFE_INTEGER. Les coordonnées fractionnaires valides restent acceptées. Aucun changement de logique du jeu ni de version/tag. Voir [spécification et historique](specs/DEVPILOT_B03_GENERIC.md).

Ajout de deux scripts de réception indépendants, d'un workflow CI PR de navigation et d'une exception de contribution DevPilot dans AGENTS.md. L'issue #2 conserve son objectif métier de garde de coordonnées mais passe au registre générique. Aucun changement de logique du jeu ni de version/tag. La garde doit encore échouer sur la base non corrigée ; résultats effectifs non mesurés. Voir [spécification et historique](specs/DEVPILOT_B03_GENERIC.md).

## DevPilot — préparation de la recette de publication contrôlée (15 décembre 2026)

Le cycle B03 est fusionné (PR #3, 543dddd). Les règles de contribution sont alignées sur le Ruleset Main actif. Un nouveau test indépendant, non encore intégré aux checks obligatoires, décrit la robustesse attendue du traitement des demandes de secteurs atlas malformées. Aucun code métier ni tag changé dans cette préparation ; test négatif attendu, non encore exécuté. Voir [spécification](specs/DEVPILOT_ATLAS_REQUESTS.md).

## DevPilot — correction de robustesse des requêtes d'atlas (15 décembre 2026)

Les collections de demandes atlas non-tableau sont traitées comme un tableau vide ; les éléments non-string sont ignorés sans perdre les demandes valides. Les validations de coordonnées et de rayon restent inchangées. PR #6 fusionnée ; contrôle atlas indépendant validé localement, puis intégré à la CI par la PR #7.

15/12/2026 — Préparation qualification DevPilot : ajout d’un oracle indépendant sur les enveloppes d’ordres d’équipage du simulateur interne. Les collections invalides doivent être assimilées à une liste vide, les entrées mal formées ignorées sans mutation. Le serveur HTTP vérifie déjà le type de collection, mais le simulateur interne appelle directement perform sur ses éléments ; null peut provoquer une exception de déstructuration. Aucun changement de code métier dans cette préparation. Le nouvel oracle doit échouer sur la base de préparation jusqu’à la correction du candidat ; il sera ajouté au contrôle CI obligatoire après correction. L’oracle atlas précédemment validé est intégré à la CI existante. Les tests n’ont pas été exécutés ici. Pas de nouvelle version du jeu.

## DevPilot — robustesse des ordres d'équipage (15 décembre 2026)

PR #9 fusionnée par DevPilot après revue humaine et CI verte, merge 5da7505. Correction de navigation.cjs : collections d'ordres absentes ou non-tableau assimilées à une liste vide, enveloppes mal formées ignorées avant perform, ordre de dispatch valide préservé. Quatre checks indépendants PASS sur le run 19a39ee136244c5e96be392ad966b129 (crew, atlas, course, M2 regressions) ; 89,72 s, une tentative, sept appels d'inférence complets. CI m2-navigation SUCCESS sur b603ec6, 16 s. Le nouvel oracle teste les enveloppes invalides et les ordres sans effet, pas tous les ordres valides effectifs. Cette PR de clôture rétablit l'organisation de la trace documentaire et ajoute l'oracle crew à la CI obligatoire ; aucun nouveau changement de logique du jeu dans cette PR. Tests de cette PR non exécutés ici. Pas de nouvelle version du jeu introduite par cette PR documentaire/CI.

## Backlog de livraison MVP — 15 décembre 2026

DevPilot cycle nominal qualifié (PR #9 Archipel, PR #30 DevPilot), oracle crew en CI (#10). Audit statique sur 9a0541275bd19809f1b52d83e323d1654592ad56 : play.html M2.2.4c dispose déjà d'interpolation, échantillonnage positions, cache carte 250 ms, FPS HUD et RTT ; drawMap(true) reste appelé à chaque frame en mer, eau, marqueurs et labels sont redessinés ; test_motion.cjs repose sur DOM/canvas simulés, pas de mesure réelle du rendu. sailing.js generate impose 1–3 îles hors départ, reveal parcourt all(), atlas exécuté côté serveur via navigation.cjs et server.py. Ce sont des pistes, pas des goulots démontrés. Priorité utilisateur : fluidité puis monde serveur cohérent, préserver boucle MVP et anciennes conceptions. Tickets de cadrage non autorisés, pas de label ready avant oracle/politique revue. Aucun code ni test exécuté.

- [MVP-PERF-01 — Navigation — instrumentation locale du rendu](https://github.com/Ryxeuf/archipel/issues/11)
- [MVP-PERF-02 — Navigation — établir la référence navigateur réelle](https://github.com/Ryxeuf/archipel/issues/12)
- [MVP-PERF-03 — Navigation — réduire le coût de rendu mesuré](https://github.com/Ryxeuf/archipel/issues/13)
- [MVP-GEO-01 — Monde — audit de la génération et de l’autorité serveur M2.2.4](https://github.com/Ryxeuf/archipel/issues/14)
- [MVP-GEO-02 — Monde — secteurs océaniques et archipels cohérents](https://github.com/Ryxeuf/archipel/issues/15)
- [MVP-SIM-01 — Monde persistant — audit de la continuité sans joueur](https://github.com/Ryxeuf/archipel/issues/16)

Ordre : PERF-01 → PERF-02 → PERF-03 (découpage selon mesures) ; GEO-01 en parallèle de cadrage, puis GEO-02 ; SIM-01 après GEO-01. Préserver la version et les sauvegardes jusqu'à arbitrage. Pas de changement de stack implicite. Ne pas confondre backlog GitHub avec file locale exécutable.

15/12/2026 — Préparation PERF-01 (issue #11) : oracle indépendant test_perf_probe.py/.cjs, fondé sur le DOM/canvas simulé de test_motion. Contrat opt-in ?perf=1, window.archipelPerf.reset()/report(), rapport JSON v1 à cinq métriques bornées à 600 observations, contexte numérique sans session, compte 0/null pour absence de mesure. Le test négatif est attendu tant que l'API n'existe pas ; il n'entre pas encore dans la CI obligatoire. Le test simulé n'est pas une mesure de FPS réelle, et ne prouve pas l'instrumentation réseau positive ; recette navigateur et revue requises. Pas de changement du jeu, version ou sauvegarde. Aucun test exécuté ici.

## 16 décembre 2026 · Préparation PERF-01A
Le ticket #11 est conservé après échec. Squelette inactif et oracle indépendant
ajoutés, échec négatif observé. Découpage et limites dans docs/specs/MVP-PERF-01-SPLIT.md.

## 16 décembre · Audit GEO et SIM
[Résultats et limites](specs/MVP-GEO-SIM-AUDIT.md) des tests de géographie,
de ressources partagées et de reprise sans client. Six lieux non vus figurent
dans le premier snapshot de la fixture. La visibilité reste à arbitrer.

### Suivi performance #21 et #22

La PR #28 active les mesures de rendu sur demande. Le test de reprise exclut les pauses courtes. Le scénario réseau de #22 distingue les réponses valides des erreurs HTTP et JSON.

### PERF-01D et E

Diagnostic local repliable, export JSON et recette Chromium à deux clients. Commandes et limites dans docs/specs/MVP-PERF-01-SPLIT.md. Prochaine mesure avec --benchmark pour #12.

### GEO-02 — expérience hors ligne

Trois graines sur 4096 secteurs chacune et rechargement v2 vérifiés. Voir docs/specs/MVP-GEO-SIM-AUDIT.md. La production conserve la v2.

### Référence PERF-02

Huit observations de 60 s consignées dans docs/specs/MVP-PERF-02.md avec les données par segment. Étape suivante pour #13, évaluer uniquement les chemins de dessin de l’eau.
