# MVP-PERF-01C — Mesures réseau

Avec ?perf=1, mesurer les réponses positions et synchronisation jusqu’au décodage JSON réussi et le coût local de l’application du monde. Aucun nouvel appel réseau. Les erreurs HTTP et JSON ne produisent aucun échantillon de succès.

## Implémentation

L'implémentation enregistre les durées de traitement des réponses réseau et l'application du monde, en utilisant un objet perfProbe pour mesurer les temps d'exécution des différentes étapes du processus de synchronisation.
