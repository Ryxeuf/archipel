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
