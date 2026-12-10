# MVP multijoueur — Atelier 05 : Roadmap de réalisation jusqu'à l'alpha

10 décembre 2026. Proposition à valider, non implémentée. Demande : cinq ateliers de recentrage, simplicité, plaisir, profondeur progressive, réutilisation de l'existant. [Cadrage](../../specs/MULTIPLAYER_MVP.md) · [Règles historiques](../../GAME_RULES.md).

## Principes et mécanismes
- MVP-W05-01 M0 audit réel du prototype, référence verte, corriger UX/rythme, extraire commandes et état hors rendu sans refonte massive.
- MVP-W05-02 M1 conception serveur minimale puis tranche verticale deux clients, même horloge/monde, navigation et présence, authentification, persistance/reconnexion et LAB minimal dès départ.
- MVP-W05-03 M2 porter économie et autres boucles existantes par tranches, concurrence et échange, missions, équipage, exploration et progression, PNJ et combat simple.
- MVP-W05-04 M3 pré-alpha privée 5–10 simultanés comme cible expérimentale puis 10–30 après mesures, sécurité, restauration, mobile, observation du plaisir et correction.
- MVP-W05-05 M4 alpha progressive seulement après A0–A5.
- MVP-W05-06 M5 enrichissements par valeur et dépendance ; 75 ateliers/309 tickets conservés.
- MVP-W05-07 Priorité P0 socle/intégrité, P1 jouabilité, P2 après test, P3 vision longue.
- MVP-W05-08 Ne pas attendre les 225 campagnes intégrales v0.20.
- MVP-W05-09 Tests ciblés plus 1/30 jours multi-graines, campagnes prolongées si dérive.
- MVP-W05-10 LAB minimal : inspection joueurs/navires/ports/stocks, journal causal, contrôle temps instance de test, snapshot/fork, commandes typées et audit admin, aucune fuite/mutation en lecture.
- MVP-W05-11 Qualification DEV indépendante, aucun push autonome non autorisé.
- MVP-W05-12 Chaque ticket petit et vérifiable, prêt seulement après validation du cadrage et dépendances, ne pas inventer capacité ou durée.

## Laboratoires reproductibles
L1 — DAG MVP-01–13 : 01 audit; 02 UX et 03 moteur après 01; 04 serveur après 03; 05 monde après 04; 06 persistance après 05; 07 marché après 06; 08 boucles après 07/02; 09 social après 07; 10 PvE après 08; 11 LAB dès 05, finalisé après 06; 12 recette après 08/09/10/11; 13 alpha après 12.

L2 — gate A0–A5 : jouabilité, intégrité, persistance, social, continuité, qualité ; un FAIL/BLOCKED/NOT RUN empêche ouverture.

L3 — deux clients puis 5–10 testeurs, mesurer latence, tick, mémoire, erreurs et restauration ; aucun seuil sans baseline.

L4 — entretien joueur après 30min : compréhension, décisions, attente, envie de retour, irritants ; échantillon et limites documentés.

Les chiffres sont des hypothèses ou calculs pédagogiques, non mesures du jeu. Comparer sur copies isolées, mêmes graines et entrées, documenter état, commandes et résultats. Aucun test exécuté.

## Arbitrages recommandés
A : refonte totale vs B : réutilisation progressive (B) ; A : qualification v0.20 entière vs B : gate réduit strict (B) ; A : architecture MMO distribuée vs B : serveur simple autoritaire à étudier (B) ; A : ouverture immédiate vs B : invitations et élargissement mesuré (B).

## Recette
- Audit et tests réels
- DAG vérifié
- deux clients et concurrence
- reprise et sauvegarde
- LAB minimal et audit
- parcours mobile/bureau
- retours de joueurs
- A0–A5 PASS avant alpha.

## Statut et limites
Aucune validation individuelle, aucun changement de code, version ou sauvegarde. Les conceptions v0.14–20 sont conservées. Les paramètres nouveaux et choix de périmètre restent à confirmer.
