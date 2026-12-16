# PERF-01B — préparation du rendu, 16 décembre 2026

Référence #21 après #20. L'injection du module de collecte par server.py et
les trois bancs Node conserve un script unique, sans requête supplémentaire.
Aucun appel à createPerfProbe en production à ce stade. Le test du collecteur
ajoute une séquence de 600 intervalles identiques après un pic ancien, afin
de distinguer une file chronologique d'un ensemble de valeurs distinctes.

Sur base 368e7f7 avec squelette et injection, test_perf_render.py réussit
sans activation puis échoue comme attendu sur l'absence de l'API opt-in.
test_m2_regressions.py a réussi. Le contrôle complémentaire du collecteur
reste à exécuter sur l'implémentation validée. Rejouer après intégration
du lot A. Les assertions du contrat global test_perf_probe.cjs restent intactes.

Pour #21, ne toucher qu'à play.html et à cette trace. Exposer uniquement avec
perf=1 les fonctions reset et report, utiliser le collecteur dès l'initialisation.
Mesurer les intervalles réels en navigation visible, écarter première frame,
reprise, pause et long intervalle, mesurer drawMap avec performance.now.
Les synchronisations et le panneau de diagnostic restent réservés aux lots C et D.

## Vérification complémentaire du 16 décembre

Assemblage temporaire sous Bubblewrap du candidat A non publié
55d5254ae3b981dfa8182c7f70e5c23586e544d2f890f973bfbed61c507ae7a9
avec la préparation adfd454. La première projection à plat a échoué
sur le chemin du fichier play.html. Après restauration de l'arborescence
archipel-m2/multiplayer, succès du collecteur avec mesures répétées,
des régressions M2, des ordres équipage, de l'atlas et du contrôle de cap.
Le diagnostic désactivé passe. L'activation échoue au point prévu,
avant l'implémentation B. Aucun changement de la preuve originale ni de
sa politique. Aucune mesure Chromium dans cette étape.
