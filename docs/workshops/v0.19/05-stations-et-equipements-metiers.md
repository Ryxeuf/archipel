# v0.19 — Atelier 05 : Stations et équipements métiers

10 décembre 2026. Nouvelle présentation, rédigée sous validation globale de Rémy (« enchaine sur la suite et valide les propositions selon tes recommendations »). Les choix ci-dessous sont délégués, non validés individuellement ; exemples pédagogiques non exécutés. [Programme initial](../../specs/V0.19_DESIGN_PLAN.md).

## Situation et intention
Un capitaine veut combiner navigation, pêche, réparation et fabrication, mais manque d'espace et de personnel.

## Mécanismes et conséquences
Station = capacité de tâche fournie par module installé et fonctionnel, accès physique, nombre de postes, outils/consommables, compétence et temps. Fonction professionnelle indépendante de station ; plusieurs stations du même type possibles, capacité réellement cumulée si personnel et ressources. Réutiliser catalogue générique de recettes, production à bord et à terre, priorité et affectations v0.15. Station inactive ne donne aucun bonus ; équipement décoratif séparé. Module durable individualisé, consommable agrégé. Stations peuvent être partagées selon créneaux, pas double tâche.

## Laboratoires à reproduire
A — 2 postes, 3 marins disponibles, tâches 3 : maximum 2 simultanées ; ajouter station sans marin ne résout rien.

B — atelier produit une planche avec 2 bois, temps/compétence reçus ; interruption conserve intrants déjà consommés.

C — table de cartes inaccessible après avarie : navigation avancée selon capacité restante, diagnostic explicite.

## Arbitrage et alternatives
Petit catalogue extensible : navigation, vigie, pêche, entretien, fabrication, soin simple, stockage ; équipements métiers spécialisés ultérieurs selon filières. Aucun métier ou compétence créé par meuble.

## Principes retenus (V19-05)
- V19-05-01 Station = capacité de tâche fournie par module installé et fonctionnel, accès physique, nombre de postes, outils/consommables, compétence et temps.
- V19-05-02 Fonction professionnelle indépendante de station ; plusieurs stations du même type possibles, capacité réellement cumulée si personnel et ressources.
- V19-05-03 Réutiliser catalogue générique de recettes, production à bord et à terre, priorité et affectations v0.15.
- V19-05-04 Station inactive ne donne aucun bonus ; équipement décoratif séparé.
- V19-05-05 Module durable individualisé, consommable agrégé.
- V19-05-06 Stations peuvent être partagées selon créneaux, pas double tâche.

## Scénarios de recette
- Affectation réelle
- recette commune
- station sans accès bloquée
- aucun double poste
- démontage conserve module et usure
- animation non autorité métier.

## Limites
Aucun test de jeu exécuté ; les nombres sont des fixtures, non des barèmes définitifs. Préserver invariants, déterminisme, sauvegarde, parité joueur/PNJ, protections Port-Libre et absence de mortalité définitive. Voir [spécification](../../specs/V0.19.md).
