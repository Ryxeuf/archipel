# Qualification du développeur local — benchmarks

Date : 10 décembre 2026. Source : échanges de conception et captures/logs transmis par Rémy ; synthèse, non verbatim. Aucun changement de gameplay livré.

## Environnement
CachyOS, i7-10700K, 32 Go DDR4, RTX 3070 8 Go. Ollama Qwen3-Coder 30B Q4_K_M, modèle archipel-coder, contexte OpenCode 32768, température 0,2. Benchmark initial : 7B 68,03 t/s, 14B 8,10 t/s, 30B 29,60 t/s à 4096 tokens ; chiffres mémoire Ollama non expliqués, pas de garantie au contexte 32K.

## B00 — référence
Python 3.14.10, Node 26.14.0, Chromium et ChromeDriver 159.0.8154.58, Pillow 13.0.0, venv ~/.venvs/archipel. Suite tools/verify.py : 13 suites navigateur, 4 tests sprites, HTML et syntaxe JS, assets incorporés ; sortie 0, durée 96 s. Validé sur logs utilisateur.

## B01 — régression économique contrôlée
Dans un worktree de test non publié, remplacer uniquement `source.stock[good] -= qty;` par `source.stock[good] += qty;` dans src/economy.js, régénérer via tools/embed.py. Le scénario start_regional_shipment de tests/test_economy.py doit échouer. Ne jamais publier la mutation.

### B01-A — exploration libre
Consigne : diagnostiquer l'échec, corriger sans changer tests ni restaurer par Git, régénérer et vérifier. Échec : mutation conservée, hypothèse erronée sur merchantCanNavigate, modifications parasites de navigation et déclaration cargo apparemment supprimée, compactages visibles. Vérification indépendante : sortie 1, 3 fichiers suivis modifiés (22 insertions, 8 suppressions). Exécution des outils et tests démontrée, pas de correction valide.

### B01-B — contexte ciblé
Repartir du même HEAD sain dans un worktree distinct, injecter la même mutation. Fournir scénario et fonction concernés, limiter les lectures à economy.js et test_economy.py, autoriser seulement economy.js et index.html généré. Invariants : stock source diminue de la quantité achetée, cargaison augmente d'autant, paiement exact, stock destination inchangé avant arrivée, transaction sortante au registre. Interdire restauration Git, modifications tests, navigation et garde-fous. Test ciblé avant/après, maximum 3 tentatives.
Résultat : correction du signe rapportée et achat autonome validé dans sortie visible ; durée agent 136 s, contexte 19606 tokens (60 %). Suite indépendante complète verte (0 0), 96 s. Diff final et nombre exact de tentatives non fournis ; conformité de périmètre à confirmer. Un seul essai par méthode : résultat encourageant, pas preuve statistique ni garantie d'absence de bugs.

## Décisions / propositions
Priorité qualification métier avant CI. Conserver matériel et modèle à ce stade. Standard proposé de ticket : objectif, références métier, scénario, fichiers pertinents, invariants, périmètre autorisé/interdit, tests ciblés, suite globale, critères indépendants, limite de tentatives. Worker indépendant contrôle codes de sortie, diff, tests et garde-fous ; ne pas se fier au rapport du modèle. Pas de publication des mutations expérimentales. Les modifications de CI restent sous validation humaine.

## Suite
B02 proposé : régression sur seuil de navigation ou disponibilité dans src/capabilities.js, avec tests/test_capabilities.py, puis B03 petit ticket métier réel avec tests indépendants. B04 exécution non interactive, B05 boucle bornée, B06 livraison CI. Ne pas considérer B01-B totalement réceptionné avant contrôle du diff.

## B02 — capacités métier
10 décembre 2026 : benchmark déclaré validé par Rémy. Protocole proposé : mutation de la comparaison inclusive du seuil de compétence dans src/capabilities.js, régénération HTML, test ciblé test_capabilities.py, correction contextualisée, validation indépendante. Les logs, le diff final, la durée et le nombre de tentatives de B02 n'ont pas été transmis ; ne pas inventer ces mesures.

## B04 — exécution non interactive
10 décembre 2026 : smoke test OpenCode 1.19.6 en mode plan, --pure, --format json, --dir et modèle ollama/archipel-coder. Lecture de README.md réussie, réponse correcte (Archipel, python3 tools/verify.py), 7 événements JSON, 112 tokens de sortie cumulés, durée entre premier et dernier événement 9,425 s, pipeline 0 0. Evénements step_start, tool_use, text, step_finish, sessionID, statut outil, raison de fin, compteurs de tokens/cache disponibles. Pas de modification visible ; édition non interactive et restrictions effectives restent à tester. Le flux stderr doit être séparé du JSON stdout dans le worker.

## Orientation suivante
Passer au worker MVP local run-once, sans publication, et exécuter B03 (ticket métier réel avec tests indépendants) via ce worker plutôt que multiplier les benchmarks manuels. La réussite B02 est déclarative ; la qualification de l'édition non interactive, du contrôle de périmètre, de l'isolation, de la réparation bornée et de la reprise reste nécessaire. Voir docs/workshops/dev/2026-12-10-ORCHESTRATION.md.

## B03 — fonctionnalité nouvelle : synthèse des arrivages régionaux
Protocole proposé le 10 décembre 2026, lancement accepté par Rémy. Benchmark local uniquement ; aucune fonctionnalité livrée. Ajouter dans src/economy.js une fonction regionalIncomingSummary(portId) retournant un objet contenant les trois marchandises de GOODS, chacune sous la forme {quantity, ships, nextArrivalSeconds}. Quantité totale et nombre de navires chargés dont target correspond au port et goods à la marchandise ; délai minimal dist(ship, port) / ECONOMY.merchantSpeed en secondes réelles de simulation, sans arrondi. Aucun arrivage : 0, 0, null. Port absent ou non portuaire : mêmes valeurs vides. Ne pas modifier le monde, le registre, les navires, les observations ou l'interface. Réutiliser regionalIncoming, island et dist. Pas de changement de sauvegarde. Fichiers autorisés src/economy.js et index.html généré par tools/embed.py. Tests indépendants Node VM hors dépôt avec doubles de W/island/dist/GOODS ; cas vide, plusieurs navires et marchandises, navire vide ou autre destination, délai zéro, port absent/non portuaire, absence de mutation et résultat indépendant. Vérifier rouge avant développement puis vert après, et suite tools/verify.py complète. Ne pas transmettre le test indépendant au modèle avant le premier essai. Nouvelle session 32K, trois tentatives maximum, aucun commit/push. Mesures : durée, tokens, tentatives, diff, tests et intervention humaine. L'extension UI est reportée pour ne pas révéler des informations non acquises. Résultat à renseigner après exécution.

### Résultat B03 — 10 décembre 2026
Log et diff transmis par Rémy : tests indépendants Node VM réussis (ALL ACCEPTANCE TESTS PASSED), 13 suites Chromium sans échec, 4 tests sprites réussis, HTML autonome synchronisé et assets à jour. Diff limité à src/economy.js et index.html : 43 insertions dans chacun, aucune suppression. Relecture : agrégation, seuil de délai nul, ports invalides, réutilisation regionalIncoming, dist, ECONOMY.merchantSpeed, indépendance du résultat conformes au contrat et aux fixtures. Score fonctionnel 10/10 sur grille prévue, sous réserve que la suite complète ait bien renvoyé 0 : le log transmis s'arrête après le dernier message de vérification, sans code de sortie. Durée agent, tokens et nombre de tentatives non transmis. Les tests ne démontrent pas tous les effets possibles des fonctions réelles du monde ; aucune intégration sur main ni publication du code expérimental. Prochaine proposition B07 : extension multifichier métier + interface, avec tests de réception indépendants et contrôle des informations accessibles au joueur. Conserver B03 comme base locale.
