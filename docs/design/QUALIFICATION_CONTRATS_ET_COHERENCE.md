# Cohérence globale et contrats métier — v0.20

Conception déléguée, non livrée.

Inventorier le commit réel, les fonctionnalités livrées, les tests et les lacunes ; distinguer historique, cible, partiellement réalisé, reçu, reporté. Un domaine possède l'état canonique de chaque fait ; autres domaines utilisent références et projections dérivées. Commande = intention, validation de préconditions, résultat accepté/refusé ; événement = fait immuable effectivement produit, daté, causal, versionné. Une transaction métier atomique peut affecter plusieurs domaines ; aucun effet partiel non prévu. Identités stables et références vérifiées ; une réservation n'est ni consommation ni transfert. Les politiques et règles historiques portent leur version. Les migrations résolvent explicitement les contradictions héritées ; ne pas cumuler ancien et nouveau mécanisme. Les vues joueur et LAB n'écrivent jamais l'état à la lecture. Définir les frontières du moteur, des adaptateurs et du rendu sans figer les frameworks.

## Arbitrage
Retenir un noyau commun transactionnel avec événements observables et projections, non un moteur par version. Rejeter réécriture totale, double stockage maître et event sourcing intégral imposé ; journal causal et snapshots suffisent si replay démontré.

## Recette
Chaîne interdomaines sans duplication; commande invalide sans mutation; références orphelines détectées; projection sans mutation; règle héritée migrée explicitement; couverture réelle distincte du plan.

[Atelier détaillé](../workshops/v0.20/01-contrats-et-coherence.md) · [Spécification](../specs/V0.20.md).
