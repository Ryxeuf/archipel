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
