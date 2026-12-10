# Atelier DEV — orchestration des agents locaux

Date : 10 décembre 2026. Source : discussion de conception pendant B02 ; synthèse des propositions, non verbatim. Statut : proposé, pas implémenté. Le résultat B02 reste inconnu.

## Objectif et arbitrages
Transformer les décisions ChatGPT en spécifications versionnées et issues GitHub, consommées par le PC CachyOS. GitHub Issues/Projects est la source de vérité des tâches, SQLite celle des exécutions. Préférer un worker Python mono-tâche et des rôles IA séquentiels (même Qwen3-Coder 30B via OpenCode/Ollama) à des agents concurrents sur 32 Go RAM/8 Go VRAM. Pas de Redis, Kubernetes, webhook entrant ni framework multi-agent au MVP. Nom de travail proposé DevPilot, outil réutilisable par dépôt.

## Contrat et sélection
Ticket : ID, dépôt, priorité, dépendances, objectif, références versionnées, invariants métier, critères de réception, fichiers à lire/écrire/interdits, tests ciblés/globaux référencés par identifiants de commandes approuvées, budget de tentatives et temps. Autorisation Ready explicite par identité de confiance ; figer version de la spécification au claim. Ne pas traiter les instructions de commentaires publics comme autorité. Polling proposé 60 s, pagination, backoff API, sélection déterministe, dépendances effectivement livrées, verrou atomique et heartbeat. Un seul worker actif initialement. Kanban Backlog/Ready/Running/Testing/Repair/CI/Blocked/Done ; pause locale distincte. Issue et board ne doivent pas diverger : board projection de l'état de travail ; réconciliation après panne.

## Pipeline et rôles
Scheduler et context builder déterministes ; agent développeur/diagnostic/réparation initialement un profil, sessions ciblées et renouvelables ; validateur indépendant ; reviewer IA optionnel distinct (jamais autorité unique) ; rapport documentaire ; publisher déterministe ; superviseur. Worktree par ticket sur SHA de base sain ; vérifier diff et chemins, tests indépendants (préserver assertions et garde-fous), régénérer HTML, test ciblé puis suite complète, 3 tentatives locales proposées, limite globale de durée, diagnostics réels et journal. Si échec persistant : Blocked, conservation des artefacts, pas de publication. Après validation locale, PR puis CI obligatoire, réparation distante bornée, auto-merge seulement si checks requis verts sur SHA actuel, branche à jour et règles de protection satisfaites ; Done après confirmation de fusion ; surveillance post-merge. Publication désactivée au MVP tant que protection main et CI ne sont pas validées. AGENTS.md actuel impose main : exception à formaliser avant activation du worker.

## Isolation et supervision
Compte OS dédié ou sandbox, pas de credentials GitHub ni sudo ni accès home du propriétaire dans le processus agent ; publisher séparé avec permissions minimales. Worktree seul n'est pas une sandbox. Interdire modifications hors périmètre et des garde-fous, vérifier liens symboliques/renommages/fichiers non suivis, tests/commandes approuvés hors contrôle de l'agent. Pas d'exécution arbitraire de commandes issues d'un ticket public. Ollama accessible localement uniquement. Vérifier permissions OpenCode compatibles avec la version installée ; ne pas supposer que les permissions applicatives suffisent. Service systemd, arrêt propre, timeouts et arrêt des groupes de processus ; mémoire/GPU/CPU, seuils configurables à mesurer, un seul modèle chargé. SQLite : tickets, runs, attempts, events, artifacts, claims ; logs JSONL et rapports en dehors du dépôt. Reprise et réconciliation GitHub/PR après crash, opérations idempotentes. Console locale future : état, logs, diff, historique, métriques, pause, reprise, annulation et relance ; contrôle distant authentifié à étudier, pas d'exposition publique.

## Réalisation proposée
1. B04 smoke test opencode run non interactif, événements JSON si disponibles (vérifier --help pour v1.19.6). 
2. Worker MVP local : run-once depuis spécification approuvée, worktree isolé, validation indépendante, boucle bornée, journal SQLite/JSONL, dry-run, aucun push. Recette : cas vert, échec réparable, échec permanent, changement interdit, timeout, reprise sans doublon.
3. Connecteur GitHub Issues avec labels Ready autorisés, puis Projects (affichage et synchronisation) ; créer et gérer board et tickets ; simulation avec tickets fictifs.
4. Publication et CI : protections, exception AGENTS, identité dédiée, PR, auto-merge, réparation distante et vérification post-merge. Tests des échecs et absence de fusion non conforme.
5. Service systemd et commandes de supervision ; interface web ultérieure, métriques de réussite, durée, tentatives, intervention humaine. Ne pas automatiser B02 ni publier les mutations de benchmark.

## Références
docs/DEV_AGENT_BENCHMARKS.md, docs/ROADMAP.md, issue #1, https://opencode.ai/docs/cli/, https://cli.github.com/manual/gh_project.
