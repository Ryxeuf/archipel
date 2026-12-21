# Où chercher

Commencer par [l'état M2](PROJECT_STATE.md) si nécessaire. Pour un ticket identifié,
aller directement à la ligne utile. [Priorités](MVP_ROADMAP.md) · [Décisions](DECISIONS.md)
· [Architecture](ARCHITECTURE.md) · [Commandes et prérequis](DEVELOPMENT.md).

Fichiers M2 sous `archipel-m2/multiplayer/`. Pour les tests de la table, se placer dans
ce dossier, puis lancer `python3 -B test_….py` ou `node test_….cjs` selon l'extension.

| Sujet | Source à consulter | Code à cibler | Test ciblé |
|---|---|---|---|
| Carte, cap et rendu | [Navigation locale](../archipel-m2/INSTALLATION.md) | `play.html` (frame, drawMapCore), `navigation.cjs` | `test_motion.cjs`, `test_navigation_http.py` |
| Génération | [Audit v2](specs/MVP-GEO-SIM-AUDIT.md) | `sailing.js` (generate, coastalBlock) | `test_geography_order.cjs` |
| Exploration et ressources | [Cartographie](design/MAPS_RUMORS_AND_KNOWLEDGE.md) | `server.py` (quantities), `sailing.js` (reveal), `crew.js` | `test_atlas.py`, `test_atlas_requests.py` |
| Commerce, contrats | [Cadrage](specs/MULTIPLAYER_MVP.md), [vision](design/ECONOMY.md) | `ocean.py`, `crew.js` (trade, deliverContract), `play.html` (acceptContract) | `test_exchange_http.py` pour les offres, `test_reception_final_trade_combat.py` pour le refus en combat |
| Équipage | [Ordres](specs/DA06D6-GAMEPLAY.md), [vision](design/CREW_AND_COMMAND.md) | `crew.js` (perform), `sailing.js` (tick) | `test_crew_orders.py` pour les enveloppes |
| Multijoueur, session | [Flux](ARCHITECTURE.md) | `server.py`, `play.html` (publishWorld, resumePassage) | `test_positions.py`, `test_exchange_http.py` |
| Monde hors ligne | [Résultats](specs/MVP-GEO-SIM-AUDIT.md) | `passage.py`, `ocean.py` | `test_offline_restart.py` |
| Interface et mobile | [DA08](specs/DA08.md), [DA12](specs/DA12.md), [DA14](specs/DA14.md) | `play.html` (renderGameHud, sailingStatus, expeditionMetrics) | `test_reception_da09_09.py`, `test_perf_chromium.py` |
| Performances | [Référence](specs/MVP-PERF-02.md) | `perf-probe.js`, `play.html` (displayedShip) | `test_perf_probe.py`, `test_perf_chromium.py --enabled` |
| Administration | [Accès](specs/DA07.md) | `admin.html`, `server.py` (authorized) | `test_reception_da07_57.py` |
| Infrastructure | [Installation M2](../archipel-m2/INSTALLATION.md) | Compose, Caddy, `backend/src/Controller/`, `deploy.sh` | [Commandes depuis la racine](DEVELOPMENT.md) |
| Assets et solo | [Intégration](ASSET_INTEGRATION.md), [direction](ART_DIRECTION.md) | `src/`, `tools/embed.py`, `assets/`, `data/` | À la racine, `python3 -B tools/verify.py solo` |

## Statut du reste du fonds

- **Actuel.** Cette page, les cinq liens de reprise ci-dessus et le code M2. Les documents
  DA décrivent des contrats de réception précis, parfois antérieurs aux livraisons.
- **Historique.** [État chronologique](PROJECT_STATUS.md), [versions et vision](ROADMAP.md),
  [M1](../multiplayer/README.md), [HTTPS solo](specs/DEPLOIEMENT_HTTPS.md),
  `TEST_REPORT*`, `TEST_GRAPHICS*`, [règles solo](GAME_RULES.md). Le routage M2
  remplace la desserte solo à la racine avec la surcharge Compose.
- **Propositions et expériences.** [Plan serveur](specs/SERVER_DESIGN_PLAN.md),
  [phases SIM](ROADMAP_WORLD_ENGINE.md), [ateliers MVP](workshops/mvp-multiplayer/README.md),
  variante de géographie #15. Vérifier la mise en œuvre avant de reprendre une étape.
- **Conception et après-MVP.** [Ateliers](workshops/README.md) et validations séparées,
  [référentiels métier](design/), [spécifications, backlogs et recettes](specs/) v0.14–20.
  Leur ordre historique ne conditionne plus le démarrage du multijoueur.
- **DevPilot en sommeil.** [Bancs](DEV_AGENT_BENCHMARKS.md), `devpilot/*.json`,
  `workshops/dev/`, `specs/DA*` et `specs/DEVPILOT_*`. Aucun chargement courant nécessaire.
  Conserver les tests indépendants et les contributions intégrées.
