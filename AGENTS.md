# Archipel

- Faire les commits directement sur `main`. Pour les travaux de ce dépôt, utiliser le dossier principal sur `main` sans créer de branche de travail.
- Pour chaque nouvelle version du jeu, créer un tag Git `v<version>` sur le commit qui introduit cette version. Utiliser le numéro affiché dans le jeu, par exemple `v0.7.2`, et conserver les tags existants.

## Traçabilité obligatoire de la conception et des modifications

- Toute idée, proposition, alternative (y compris rejetée ou reportée), conception, atelier, principe, arbitrage, décision, validation et modification du projet doit être documentée et versionnée dans Git. Ne pas attendre la consolidation d'une version pour archiver un atelier ou une décision.
- Enregistrer les présentations détaillées, exemples, laboratoires, scénarios de recette et listes de principes dans `docs/workshops/<version>/` ; conserver les validations et leur formulation dans des fichiers distincts. Dater, identifier les sources et distinguer proposition, validation individuelle/globale, reconstitution et résultat mesuré. Ne pas présenter une reconstitution comme un verbatim.
- Maintenir les référentiels métier dans `docs/design/` et les spécifications/tickets/tests dans `docs/specs/` ; actualiser les documents concernés à chaque évolution. Toute modification du code, des assets, des paramètres ou de la documentation doit être associée à une trace explicative versionnée (motif, portée, conséquences, tests ou limites). Préserver l'historique des décisions et expliciter tout remplacement ou contradiction.
- Commiter directement sur `main` selon les règles ci-dessus, publier et vérifier le commit dès que le travail est achevé. Aucun changement de version ou tag du jeu pour un commit purement documentaire. Si un blocage empêche la publication, l'indiquer explicitement. Cette règle s'applique également aux agents de développement et de conception.

## Exception explicite — contributions DevPilot (15 décembre 2026)

Les modifications proposées par DevPilot sont préparées sur des branches `devpilot/<run-id>` isolées et soumises à une pull request avec revue humaine. Cette exception remplace, pour ces seules contributions, la règle de commit direct sur main. Les tests de réception, politiques locales, workflows CI et règles de protection sont administrés séparément de l'agent. Le push et la fusion automatiques restent interdits tant que les garde-fous et protections CI ne sont pas validés. Les règles de traçabilité et de versionnement restent applicables. Les commits de préparation des tests et documents par le mainteneur restent sur main conformément à la règle existante.
