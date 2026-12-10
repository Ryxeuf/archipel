# v0.19 — Atelier 10 : Transformation, démontage, transfert et revente

10 décembre 2026. Nouvelle présentation, rédigée sous validation globale de Rémy (« enchaine sur la suite et valide les propositions selon tes recommendations »). Les choix ci-dessous sont délégués, non validés individuellement ; exemples pédagogiques non exécutés. [Programme initial](../../specs/V0.19_DESIGN_PLAN.md).

## Situation et intention
Un capitaine souhaite convertir un navire de transport en atelier flottant tout en honorant ses contrats.

## Mécanismes et conséquences
Transformation = plan différentiel versionné et travaux : vérifier contraintes futures, personnes/biens/contrats, espace de dépôt, droits et financement. Démontage conserve instances réutilisables, usure et propriété, ou recyclage causal selon recette ; aucun remboursement intégral automatique. Étapes peuvent rendre navire temporairement indisponible, reprise après interruption ; travaux structurels au chantier. Aucun changement de coque ne supprime historique ou contenu ; remplacement réellement par autre navire exige ID distinct et transferts explicites. Vente, location et prise réutilisent titre/garde/contrôle, droits tiers, engagements et reconnaissance v0.16–17. Commandement distinct du propriétaire.

## Laboratoires à reproduire
A — cale 80, fret 70, cible 60 : transfert réel de 10 au dépôt admissible avant réduction, sinon bloqué.

B — module démonté état 60%, remis en stock garde unique, revente à prix négocié, pas valeur initiale garantie.

C — contrat actif sur capacité 40, transformation réduit à 30 : renégociation ou autre moyen autorisé avant travail incompatible.

## Arbitrage et alternatives
Transformation par différence et chantier réel ; conservation des identités, modules et contrats ; rejet de reset instantané et de liquidation automatique des biens tiers.

## Principes retenus (V19-10)
- V19-10-01 Transformation = plan différentiel versionné et travaux : vérifier contraintes futures, personnes/biens/contrats, espace de dépôt, droits et financement.
- V19-10-02 Démontage conserve instances réutilisables, usure et propriété, ou recyclage causal selon recette ; aucun remboursement intégral automatique.
- V19-10-03 Étapes peuvent rendre navire temporairement indisponible, reprise après interruption ; travaux structurels au chantier.
- V19-10-04 Aucun changement de coque ne supprime historique ou contenu ; remplacement réellement par autre navire exige ID distinct et transferts explicites.
- V19-10-05 Vente, location et prise réutilisent titre/garde/contrôle, droits tiers, engagements et reconnaissance v0.16–17.
- V19-10-06 Commandement distinct du propriétaire.

## Scénarios de recette
- Réduction sans place refusée
- occupant relocalisé par activité réelle
- module unique
- annulation conserve travaux réalisés
- revente ne transfère pas connaissances/loyauté
- sauvegarde au chantier.

## Limites
Aucun test de jeu exécuté ; les nombres sont des fixtures, non des barèmes définitifs. Préserver invariants, déterminisme, sauvegarde, parité joueur/PNJ, protections Port-Libre et absence de mortalité définitive. Voir [spécification](../../specs/V0.19.md).
