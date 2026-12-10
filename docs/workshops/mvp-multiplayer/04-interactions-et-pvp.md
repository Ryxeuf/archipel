# MVP multijoueur — Atelier 04 : Interactions multijoueurs, coopération et PvP

10 décembre 2026. Proposition à valider, non implémentée. Demande : cinq ateliers de recentrage, simplicité, plaisir, profondeur progressive, réutilisation de l'existant. [Cadrage](../../specs/MULTIPLAYER_MVP.md) · [Règles historiques](../../GAME_RULES.md).

## Principes et mécanismes
- MVP-W04-01 Joueur possède un capitaine et un navire au départ, équipage PNJ.
- MVP-W04-02 Monde réel partagé même à faible population ; positions des autres visibles selon perception, pas de carte omnisciente.
- MVP-W04-03 Marché commun, échange direct en proximité/port, offre et acceptation versionnées, réservations et transfert atomique ; modification annule consentement précédent, annulation libère réservations non consommées.
- MVP-W04-04 Chat local/port et canal global optionnel pour alpha privée, blocage/signalement, limites anti-spam, modération et audit avec accès limité.
- MVP-W04-05 Pas de partage de mot de passe, compte et personnage distincts, pas import automatique sauvegarde solo.
- MVP-W04-06 Coopération légère : rendez-vous, exploration parallèle, échange, aide, escortes informelles ; contrats collectifs/équipage partagé reportés.
- MVP-W04-07 Combat PNJ facultatif avec mécanique simple existante, cible commune et engagement exclusif au départ pour éviter duplication, état et issue persistants.
- MVP-W04-08 Aucun PvP hostile libre à l'ouverture ; duels consentis éventuellement après alpha, sans perte patrimoniale et avec consentement révoqué avant engagement, règles à concevoir.
- MVP-W04-09 Pas d'attaque hors connexion.
- MVP-W04-10 Protection contre blocage physique de quai et grief de marché via règles explicites non arbitraires ; ne pas garantir profit.

## Laboratoires reproductibles
L1 — A offre 10 bois contre 80 PO, B accepte ; vérifier fonds et lots, transfert unique. Si A modifie à 90, nouvelle acceptation nécessaire.

L2 — A et B voient même PNJ à proximité ; engagement réservé à A ; B ne peut percevoir secret ni recevoir seconde prime.

L3 — joueur bloqué et signalement chat : messages masqués pour destinataire, signalement traité par admin habilité, aucune sanction automatique.

L4 — test deux clients sur même marché avec déconnexion après commit et retry ; aucun double débit.

Les chiffres sont des hypothèses ou calculs pédagogiques, non mesures du jeu. Comparer sur copies isolées, mêmes graines et entrées, documenter état, commandes et résultats. Aucun test exécuté.

## Arbitrages recommandés
A : PvP libre vs B : PvE d'abord (B) ; A : équipage partagé vs B : capitaines indépendants coopérants (B) ; A : chat global obligatoire vs B : local et global optionnel modérable (B) ; A : échange asynchrone complexe vs B : échange direct atomique (B).

## Recette
- Deux joueurs se rencontrent et échangent
- refus explicite si fonds/lot indisponible
- aucune attaque non consentie joueur
- combat PNJ sans double prime
- chat contrôlable
- aucun secret dans client
- monde jouable seul.

## Statut et limites
Aucune validation individuelle, aucun changement de code, version ou sauvegarde. Les conceptions v0.14–20 sont conservées. Les paramètres nouveaux et choix de périmètre restent à confirmer.
