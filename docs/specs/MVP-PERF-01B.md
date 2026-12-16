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

## Premier banc Chromium pour #24

test_perf_chromium.py utilise ChromeDriver et Chromium en mode headless
avec sandbox normale, serveur M2 sur boucle locale et base temporaire.
Le préfixe /play est adapté par le banc, sans Symfony ni déploiement.
Le script est réservé aux sources revues par le mainteneur et ne fait
pas partie des contrôles exécutés sur code agent non approuvé.

Sur la préparation avec squelette inactif, Chromium 159.0.8154.58,
le 16 décembre 2026, le jeu a navigué quatre secondes sans diagnostic,
déplacement horizontal de 96,39 unités en 1280 × 800 et 96,11 en
390 × 844 avec émulation mobile. Profils successifs, aucune preuve de
concurrence entre deux joueurs. Avec --enabled, échec attendu sur la
vérification de présence de l'API dès le premier format. À rejouer après
intégration de B. Interface, export, comparaison de trafic et mesures
de 60 secondes restent à qualifier. Aucun seuil FPS déduit de ce test.

Après fusion du collecteur #27 et de l'audit #25, nettoyage des trois lignes
vides avec espaces dans le module. Contrôle du collecteur ajouté à la CI
et retrait des identifiants Git persistants du checkout. La consigne locale
de livraison évolue à la demande du propriétaire selon AGENTS.md.

Note d'implémentation : Les mesures sont activées uniquement avec perf=1.
Le collecteur est initialisé dès le chargement. Les intervalles de frame
et les temps de rendu sont enregistrés via performance.now(). Aucune
allocation inutile en mode désactivé. Les données rapportées ne contiennent
aucun identifiant personnel.
