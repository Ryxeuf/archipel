# Référence Chromium du 16 décembre 2026

Le script et le client correspondent à la PR #31, commit 1b0e299.
Commande depuis archipel-m2/multiplayer avec Chromium 159.0.8154.58
en mode headless, python3 -B test_perf_chromium.py --benchmark.
Le serveur temporaire est local. Deux profils simultanés, bureau 1280 × 800
et mobile émulé 390 × 844, densité 1. Chaque client navigue pendant
60 s par scénario et renverse son cap toutes les 7,5 s. Navigation centrée
puis globale sur le même trajet, d’abord sur carte de départ en exploration,
ensuite sur 16 384 cellules simulées côté client. Aucune sauvegarde réelle.

Pour reproduire le tableau, lancer python3 docs/specs/perf_summary.py
docs/specs/perf-before.jsonl depuis la racine. Temps en ms. Moyennes
pondérées par nombre de mesures. Les P95 sont les médianes des huit
P95 de segment. Les FPS correspondent à 1000 divisé par la moyenne
des intervalles enregistrés. La colonne Eau est incluse dans Carte.
Le chronomètre mesure le temps JS de soumission des commandes Canvas,
sans isoler le GPU. Positions et Synchro incluent le décodage JSON.
Application correspond au traitement local du snapshot.

| Largeur | Vue | Cellules | Canvas final | FPS | P95 image | Carte | P95 carte | Eau | Application | Positions | Synchro |
|---:|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 390 | centered | 373 | 365×462 | 60.002 | 16.7 | 0.707 | 1.1 | 0.122 | 2.088 | 7.449 | 21.85 |
| 1280 | centered | 375 | 1210×500 | 60.002 | 16.7 | 0.771 | 1.15 | 0.182 | 3.269 | 7.296 | 20.887 |
| 390 | global | 376 | 365×462 | 60.003 | 16.7 | 0.685 | 1.0 | 0.119 | 1.675 | 9.815 | 20.356 |
| 1280 | global | 375 | 1210×542 | 60.002 | 16.8 | 0.767 | 1.1 | 0.203 | 2.0 | 11.754 | 17.081 |
| 1280 | centered | 16384 | 1210×500 | 60.002 | 16.8 | 0.429 | 0.8 | 0.107 | 1.25 | 5.547 | 10.775 |
| 390 | centered | 16384 | 365×462 | 60.002 | 16.75 | 0.405 | 0.75 | 0.073 | 0.856 | 6.504 | 11.9 |
| 1280 | global | 16384 | 1210×542 | 60.002 | 16.7 | 0.198 | 0.3 | 0.06 | 0.775 | 2.549 | 15.962 |
| 390 | global | 16384 | 365×442 | 59.986 | 16.7 | 0.191 | 0.3 | 0.045 | 0.75 | 4.661 | 9.869 |

Les fréquences observées atteignent environ 60 FPS. Pas de décrochage
démontré par ces médianes. La soumission du dessin de l’eau représente
environ 17 à 30 % du temps Carte selon la vue. Pour #13, isoler la
réduction du nombre de rectangles dans les chemins mis en cache et
comparer à scénario identique. Un changement du nombre de rectangles
ne garantit pas un gain de fréquence. La machine effectuait aussi des tests
pendant la première fenêtre. Les variations réseau ou de charge et la taille
du canvas limitent les comparaisons entre fenêtres. Aucune extrapolation
aux téléphones physiques ni à un serveur distant.
