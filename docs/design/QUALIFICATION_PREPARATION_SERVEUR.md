# Préparation serveur et concurrence — v0.20

Conception déléguée, non livrée.

Préparer moteur indépendant du navigateur et adaptateurs ; serveur futur autorité unique sur horloge, RNG, commandes, droits, état et résultats, client non fiable et affichage local seulement. Contrats versionnés commande (ID idempotence, acteur authentifié par serveur, cible, payload, version attendue si nécessaire) et résultat (accepté/refusé, événements visibles, version, motif filtré). Ordre canonique décidé par serveur ; concurrence sur stock, fonds, garde, station, contrat et mandat, validation atomique au commit. Rejeu même ID/payload restitue résultat autorisé sans nouvel effet ; ID réutilisé avec payload différent refusé. Déconnexion/reconnexion : snapshot filtré et suite de changements, déduplication, resynchronisation en cas de trou, pas de pause individuelle. Persistance transactionnelle, sauvegarde/restauration, journal causal et outbox éventuelle à étudier ; pas d'event sourcing intégral imposé. Permissions joueur/observateur/GM/admin côté serveur, audit, limites et tests de fuite ; pas de secrets dans client. Préparer charge, disponibilité, maintenance, déploiement et récupération ; ne pas figer base, framework, transport ou topologie avant prototypes et mesures. Gate serveur après réception du prototype, alpha après validation multiacteurs et exploitation.

## Arbitrage
Retenir serveur autoritaire, noyau métier réutilisé et approche incrémentale ; rejeter client autoritaire, synchronisation pair-à-pair comme source de vérité, microservices imposés et choix technologique prématuré. Cette version ne livre aucun backend.

## Recette
Concurrence déterministe et sans double effet; retry idempotent; refus ID divergent; droits vérifiés côté moteur; resynchronisation et projection filtrée spécifiées; critères serveur documentés.

[Atelier détaillé](../workshops/v0.20/12-preparation-serveur.md) · [Spécification](../specs/V0.20.md).
