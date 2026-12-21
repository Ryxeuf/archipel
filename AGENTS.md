# Archipel

Jeu navigateur de piraterie, navigation par carte, exploration, commerce et équipage.
Priorité au MVP multijoueur persistant. Deux personnes doivent pouvoir jouer ensemble
une heure, chacune avec son bateau, progresser et reprendre leur partie.

## Commencer par le besoin joueur

- Délimiter le changement et ses critères. Vérifier `git status -sb`, récupérer `origin/main`
  et préserver les modifications existantes. Lire les consignes du périmètre, dont
  [backend/AGENTS.md](backend/AGENTS.md) pour Symfony.
- Si nécessaire, lire [l'état court](docs/PROJECT_STATE.md). Pour choisir le prochain
  chantier, voir [la seule roadmap opérationnelle](docs/MVP_ROADMAP.md).
  Prioriser intégrité des acquis et continuité, puis intérêt de la boucle et confort.
- Utiliser [l'index](docs/INDEX.md) pour trouver une référence, un module et son test.
  Vérifier les tickets et PR pertinents avant de créer un doublon. Le code et les résultats
  de tests priment sur un statut historique ou une issue fermée.
- Développement direct avec Codex. L'outillage autonome est en sommeil. Préserver ses
  apports et contrôles sans relancer les campagnes ni modifier des services externes.

## Routage natif Codex

- Profil Développeur par défaut : GPT-6.2 Sol / medium. Choisir Architecte
  (GPT-6.3 Astra / high) pour concurrence, transactions, sauvegardes, sécurité,
  synchronisation, architecture et performances difficiles ; Exécutant
  (GPT-6 Luna / low ou medium) pour modifications simples et isolées.
  Génération procédurale complexe : Sol / high. Vérifier les modèles disponibles
  avant de recommander un autre modèle ; la sélection explicite de l'utilisateur prime.
- Travailler directement avec le modèle principal. Déléguer explicitement à un agent
  natif de `.codex/agents/` uniquement si la tâche est isolable et le gain concret,
  sans dupliquer l'analyse ni transmettre tout le contexte. Pas de délégation en cascade.
- Après un échec, corriger à partir des diagnostics ; après deux tentatives infructueuses,
  réévaluer et escalader si nécessaire. Si le principal ne peut pas changer de modèle,
  recommander la reprise ou déléguer une investigation bornée si cela vaut son coût.
- Priorité au jeu et aux tests déterministes ; aucun orchestrateur, API additionnelle,
  classification par LLM ou réactivation de DevPilot. Voir [routage IA](docs/AI_ROUTING.md)
  pour les capacités, les commandes natives et les limites.

## Carte du dépôt

- **Jeu actuel** dans `archipel-m2/multiplayer/`. `play.html` contient le client JS,
  l'interface et le rendu Canvas. `server.py` sert HTTP et persiste dans SQLite.
  `ocean.py` et `passage.py` simulent le monde et les trajets. Node exécute
  `navigation.cjs` avec `sailing.js` et `crew.js`. Aucun build JS pour M2.
- `backend/` contient Symfony 8.2 (PHP ≥ 8.4). FrankenPHP, Caddy et les deux fichiers
  Compose relient `/play` et `/play/api/*` au service M2. Voir [flux](docs/ARCHITECTURE.md).
- `multiplayer/` à la racine est M1. `index.html`, `src/`, `tests/` relèvent du solo.
  Ne pas reporter un changement entre variantes sans besoin explicite.
- [Assets](docs/ASSET_INTEGRATION.md) dans `assets/` et `data/`. Préserver les sources,
  animations et rendus de secours. Régénérer les sorties concernées via les outils existants.

## Conventions et invariants

- Diff ciblé, noms et style locaux. Réutiliser les règles en place. Éviter refonte,
  abstraction ou dépendance sans bénéfice démontré. Garder le nom du jeu configurable.
- Distinguer affichage prédit et état confirmé. Le serveur arbitre les trajets,
  découvertes, ressources communes et ordres. Ne pas élargir la confiance au client.
- Préserver identifiants, graine, versions de sauvegardes, carte personnelle et volume
  SQLite. Tester reprise, concurrence et rejeu pour les écritures partagées.
- Préserver les contrôles d'origine, sessions et accès admin. Aucun secret dans Git,
  aucun essai sur les données de production. Utiliser des bases temporaires.
- Reproduire les bugs avant correction. Mesurer les problèmes de performance sur
  des scénarios comparables. Préserver la navigation par carte et les usages tactiles.

## Vérifier depuis la racine

- Python 3.11+ et Node 20+. Lancer `python3 -B archipel-m2/multiplayer/dev.py`
  puis ouvrir `http://127.0.0.1:8080/play` (monde jetable).
- Cibler d'abord le test du domaine ou `python3 -B tools/verify.py fast`.
- Avant livraison M2, `python3 -B tools/verify.py m2`, puis `python3 -B tools/verify.py e2e`
  avec navigateur et pilote compatibles. Vérifier aussi les interactions touchées.
- Pour le solo, `python3 -B tools/verify.py` garde son sens historique.
  Voir [développement](docs/DEVELOPMENT.md) pour prérequis, contrôles et déploiement.
- Ne pas désactiver de contrôle, affaiblir une assertion ou cacher un échec.
  Distinguer régression, attente non livrée et prérequis absent. Mentionner les tests omis.

## Contexte et traçabilité

- Rechercher par symbole et chemin avec `rg`. Lire les extraits utiles et le diff ciblé.
  Éviter de relire les fichiers inchangés, historiques, binaires, dépendances et sorties
  générées. Filtrer les logs sur les erreurs en conservant le code de sortie.
- Réutiliser les commandes existantes. Éviter les plans répétés et les explications déjà
  documentées. Approfondir autant que nécessaire pour la fiabilité, la sécurité et le sens.
- Toute idée, proposition, alternative rejetée ou reportée, conception, atelier, principe,
  arbitrage, décision, validation et modification est tracée dans Git dès le travail réalisé.
  Pour chaque changement (code, assets, paramètres, documentation), expliquer motif, portée,
  conséquences, tests ou limites dans le commit ou la documentation pertinente.
- Archiver présentations, exemples, laboratoires, scénarios et principes dans
  `docs/workshops/<version>/`. Isoler les validations et leur formulation. Dater, sourcer,
  distinguer proposition, validation individuelle ou globale, reconstitution et mesure.
  Ne jamais présenter une reconstitution comme un verbatim.
- Maintenir les référentiels dans `docs/design/`, spécifications, tickets et tests décrits dans
  `docs/specs/`. Préserver les décisions et expliciter toute contradiction ou substitution.
  Résumer les seuls choix structurants dans [Décisions](docs/DECISIONS.md).
- Actualiser uniquement les documents touchés. Garder l'état court sans journal cumulatif.
  Conclure par une livraison brève, résultats, limites et point de reprise.

## Git et GitHub

- Branche dédiée, commits atomiques, PR vers `main` protégée depuis le 15 décembre 2026.
  Aucun push direct, même pour les tests ou la conception. Vérifier les checks obligatoires
  avant fusion. Respecter l'autorisation donnée et signaler tout blocage de publication.
- Pour chaque nouvelle version du jeu, taguer le commit qui l'introduit avec le numéro
  affiché (`v<version>`). Conserver les tags existants. Aucun tag ni changement de version
  pour la documentation seule.
- Exception historique DevPilot, décisions des 15 et 16 décembre 2026. Branches isolées
  `devpilot/<run-id>`, PR et revue humaine par défaut. Pour les seuls tickets autorisés
  localement, le service de confiance pouvait remplacer cette revue après vérification
  du contrat, de la base, de la politique, du périmètre et des preuves, puis publier et
  fusionner le commit exact après CI obligatoire verte et contrôle des protections.
  Le modèle isolé n'a aucun droit de publication. Tests de réception, politiques, CI et
  protections restent administrés séparément. Traçabilité et versionnement restent requis.
  Cette exception ne donne aucun droit de fusion à Codex.
