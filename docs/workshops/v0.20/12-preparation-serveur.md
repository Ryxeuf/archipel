# v0.20 — Atelier 12 : Préparation serveur et concurrence

10 décembre 2026. Nouvelle présentation sous validation globale explicite de la poursuite et des recommandations ; détails délégués, non validés individuellement. Aucun test de moteur exécuté. [Programme](../../specs/V0.20_DESIGN_PLAN.md).

## Situation et intention
Deux capitaines tentent d'acheter le dernier lot de bois au même instant ; l'un perd la connexion après acceptation mais avant de recevoir la réponse.

## Mécanismes et principes identifiés
- V20-12-01 Préparer moteur indépendant du navigateur et adaptateurs ; serveur futur autorité unique sur horloge, RNG, commandes, droits, état et résultats, client non fiable et affichage local seulement.
- V20-12-02 Contrats versionnés commande (ID idempotence, acteur authentifié par serveur, cible, payload, version attendue si nécessaire) et résultat (accepté/refusé, événements visibles, version, motif filtré).
- V20-12-03 Ordre canonique décidé par serveur ; concurrence sur stock, fonds, garde, station, contrat et mandat, validation atomique au commit.
- V20-12-04 Rejeu même ID/payload restitue résultat autorisé sans nouvel effet ; ID réutilisé avec payload différent refusé.
- V20-12-05 Déconnexion/reconnexion : snapshot filtré et suite de changements, déduplication, resynchronisation en cas de trou, pas de pause individuelle.
- V20-12-06 Persistance transactionnelle, sauvegarde/restauration, journal causal et outbox éventuelle à étudier ; pas d'event sourcing intégral imposé.
- V20-12-07 Permissions joueur/observateur/GM/admin côté serveur, audit, limites et tests de fuite ; pas de secrets dans client.
- V20-12-08 Préparer charge, disponibilité, maintenance, déploiement et récupération ; ne pas figer base, framework, transport ou topologie avant prototypes et mesures.
- V20-12-09 Gate serveur après réception du prototype, alpha après validation multiacteurs et exploitation.

## Laboratoires reproductibles à implémenter
A — stock 10, deux commandes de 8 : si achat indivisible, une réussit et une est refusée ; si clause partielle, 8 puis 2.

B — commit réussi, réponse perdue, retry même ID : aucun second débit.

C — deux ordres sur mandat révoqué à même temps, ordre canonique et préconditions historiques vérifiés.

D — client reçoit révision 10 puis 12 sans 11 : demander delta manquant ou snapshot filtré, aucune supposition sur état caché.

Variables : modifier uniquement les entrées déclarées, conserver seed/config/version/snapshot, comparer état avant/après, événements et invariants. Les calculs sont pédagogiques, non résultats mesurés. Utiliser un fork, aucune mutation originale.

## Arbitrage et alternatives
Retenir serveur autoritaire, noyau métier réutilisé et approche incrémentale ; rejeter client autoritaire, synchronisation pair-à-pair comme source de vérité, microservices imposés et choix technologique prématuré. Cette version ne livre aucun backend.

## Recette
- Concurrence déterministe et sans double effet
- retry idempotent
- refus ID divergent
- droits vérifiés côté moteur
- resynchronisation et projection filtrée spécifiées
- critères serveur documentés.

## Limites et sources
[Spécification v0.20](../../specs/V0.20.md), [règles](../../GAME_RULES.md), [laboratoire](../../design/WORLD_LABORATORY.md). Les règles reçues v0.14–19 priment ; aucun chantier différé n'est implicitement livré.
