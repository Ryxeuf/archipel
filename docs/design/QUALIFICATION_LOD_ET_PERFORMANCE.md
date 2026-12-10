# Niveaux de simulation et performances — v0.20

Conception déléguée, non livrée.

Distinguer précision du modèle, cadence métier et cadence d'affichage. Simulation détaillée pour activités nécessitant positions et interactions fines ; agrégation pour activités compatibles, déclenchée par activité/contraintes, pas seule proximité du joueur. Contrat de promotion/rétrogradation : ID, temps, biens, garde, réservations, contrats, RNG, événements et connaissances conservés, aucune double matérialisation. Interdire agrégation si événement critique non représentable ; découper au prochain événement ou simuler détail. Définir équivalence stricte entre modes continu/segmenté/reprise/rendu à même modèle ; entre niveaux de détail distincts, comparer invariants et effets essentiels, écarts explicités et approuvés. Profiling par phase et domaine ; p50/p95/p99/max, débit logique, mémoire, taille sauvegarde, croissance événements/graphes, coût transitions. Pas de suppression de preuve ou dette pour gagner mémoire. Budgets par cible mesurés avant recette, seuils fixés sur référence et charge déclarée ; ne pas confondre PC de développement et matériel serveur.

## Arbitrage
Retenir simulation événementielle hybride avec transitions contrôlées ; rejeter gel hors écran, raccourcis économiques et objectif de FPS comme seule mesure. Pas de choix de sharding ou parallélisme distribué avant benchmark.

## Recette
Aucun acteur dupliqué; transition conserve droits et biens; événement critique traité; replay strict même modèle; écarts LOD justifiés; profilage reproductible; aucune croissance non bornée sans diagnostic.

[Atelier détaillé](../workshops/v0.20/09-lod-et-performance.md) · [Spécification](../specs/V0.20.md).
