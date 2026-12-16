# Archipel

- Toute contribution, humaine ou DevPilot, passe désormais par une branche et une pull request vers `main`, protégée par le Ruleset Main depuis le 15 décembre 2026. Ne pas pousser directement sur `main`.
- Pour chaque nouvelle version du jeu, créer un tag Git `v<version>` sur le commit qui introduit cette version. Utiliser le numéro affiché dans le jeu, par exemple `v0.7.2`, et conserver les tags existants.

## Traçabilité obligatoire de la conception et des modifications

- Toute idée, proposition, alternative (y compris rejetée ou reportée), conception, atelier, principe, arbitrage, décision, validation et modification du projet doit être documentée et versionnée dans Git. Ne pas attendre la consolidation d'une version pour archiver un atelier ou une décision.
- Enregistrer les présentations détaillées, exemples, laboratoires, scénarios de recette et listes de principes dans `docs/workshops/<version>/` ; conserver les validations et leur formulation dans des fichiers distincts. Dater, identifier les sources et distinguer proposition, validation individuelle/globale, reconstitution et résultat mesuré. Ne pas présenter une reconstitution comme un verbatim.
- Maintenir les référentiels métier dans `docs/design/` et les spécifications/tickets/tests dans `docs/specs/` ; actualiser les documents concernés à chaque évolution. Toute modification du code, des assets, des paramètres ou de la documentation doit être associée à une trace explicative versionnée (motif, portée, conséquences, tests ou limites). Préserver l'historique des décisions et expliciter tout remplacement ou contradiction.
- Commiter sur une branche, publier une PR et vérifier les checks obligatoires avant fusion. Aucun changement de version ou tag du jeu pour un commit purement documentaire. Si un blocage empêche la publication, l'indiquer explicitement. Cette règle s'applique également aux agents de développement et de conception.

## Exception explicite — contributions DevPilot (15 décembre 2026)

Les modifications proposées par DevPilot sont préparées sur des branches `devpilot/<run-id>` isolées et soumises à une pull request avec revue humaine. Ce processus respecte la règle générale de PR obligatoire. Les tests de réception, politiques locales, workflows CI et règles de protection sont administrés séparément de l'agent. Le push et la fusion automatiques restent interdits tant que les garde-fous et protections CI ne sont pas validés. Les règles de traçabilité et de versionnement restent applicables. Les commits de préparation des tests et documents par le mainteneur passent également par une PR. La règle historique de commit direct est remplacée par ce workflow protégé.

## Livraison automatique DevPilot — 16 décembre 2026

Décision explicite du propriétaire après validation du candidat #20.
La revue humaine systématique est remplacée pour les tickets DevPilot
autorisés localement par une vérification automatique du contrat, de la
base, de la politique, du périmètre et des preuves de réception. Le service
de confiance peut créer la PR et fusionner sur le commit exact après CI
obligatoire réussie et vérification des protections. Le modèle isolé ne
dispose d'aucun droit de publication. Les interdictions de modification
des contrôles et les règles de traçabilité restent applicables.
