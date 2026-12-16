# Navigation mesurée — 16 décembre 2026

Source mainteneur et incident documenté du ticket #11. Son contrat initial
et ses preuves restent intacts. Aucun changement de version ni de sauvegarde.
Chaque lot exige sa propre base, sa politique revue et ses contrôles protégés.

* A — Collecteur isolé dans perf-probe.js, sans chargement par le jeu.
  Les cinq séries ont chacune 600 valeurs au plus, P95 au rang supérieur,
  statistiques vides nulles et compte nul. Oracle Node séparé et lanceur Python.
  Sur le squelette inactif, échec attendu observé « collector not implemented ».
* B — Brancher le script par injection serveur comme sailing.js avec adaptation
  des bancs Node. Mesurer les intervalles en navigation visible et drawMap.
  Écarter les interruptions de visibilité et la première frame de reprise.
* C — Mesurer applyServerWorld et les réponses positions/sync après décodage
  réussi. Vérifier les erreurs et comparer les nombres de requêtes.
* D — Activer exclusivement via ?perf=1. Afficher FPS, P95 et durées au plus
  une fois par seconde, remise à zéro et export local sans identifiants.
  Le contrat complet test_perf_probe.py devra passer avant intégration finale.
* E — Contrôler sous Chromium bureau et mobile, deux clients si possible,
  désactivation, export et invariance du trafic. Préparer ensuite #12.

La modularisation ultérieure séparera rendu maritime, réseau, interface et CSS
par étapes réversibles avec contrôle des sauvegardes et du déploiement.
Aucune activation de ce module de préparation dans cette contribution.

L'implémentation utilise un Map pour stocker les buffers de mesures avec une limite de 600 éléments par clé, en ignorant les valeurs négatives ou non finies.

## Recette mainteneur D et E du 16 décembre 2026

Ouvrir /play?perf=1 pour le panneau repliable. Son affichage est recalculé
au plus une fois par seconde pendant les frames. Le FPS est l’inverse de
l’intervalle moyen en secondes. Les durées sont en millisecondes.
Le bouton de remise à zéro efface échantillons et horloge. Exporter JSON
télécharge localement le rapport version 1 sans état du joueur.

Depuis archipel-m2/multiplayer, lancer python3 -B test_perf_chromium.py
puis la même commande avec --enabled. Deux profils Chromium 159 simultanés
ont navigué sur un serveur M2 temporaire en 1280 × 800 et 390 × 844,
avec et sans diagnostic. Déplacement observé autour de 96 unités en
quatre secondes. Le test vérifie l’absence du panneau par défaut,
le contenu et la largeur du panneau actif, la lecture du blob JSON
identique au rapport, la remise à zéro synchrone et l’absence de fetch
pendant ces deux actions. Le clic est intercepté pour éviter un fichier
dans les téléchargements de l’utilisateur. Le scénario réseau Node
compare exactement les appels avec et sans activation, y compris les
échecs HTTP et JSON. Les contrôles réseau et global entrent dans la CI.
Il ne s’agit pas d’une mesure de l’instance déployée.

L’option --benchmark mesure quatre fenêtres de 60 s sur deux clients.
Huit segments alternés permettent de respecter la limite du cap manuel
et de vider le collecteur avant saturation. La carte enrichie est
synthétique, avec 128 × 128 cellules ajoutées sur les clients temporaires.
Le chronométrage additionnel du dessin de l’eau est limité à cette recette.
