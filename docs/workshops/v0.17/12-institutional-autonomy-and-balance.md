# v0.17 — Atelier 12 : Autonomie, équilibrage et laboratoire

**Statut : reconstitution enrichie à partir du référentiel et des validations accessibles**. Le référentiel Git est reproduit exactement ; il reste une synthèse. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/INSTITUTIONAL_AUTONOMY_AND_BALANCE.md) · [Spécification](../../specs/V0.17.md).

## Intention et situation
La même région est simulée sans joueur sur plusieurs horizons, avec ou sans perturbation économique ou politique.

## Mécanismes, discussion et arbitrages
Moteur commun déterministe, connaissance limitée, pas de quotas ni correction cachée ; niveau de détail, registre versionné, joueur/observateur/lab/admin distincts, interventions auditées sur fork. Validation globale des recommandations transversales, pas d'atelier détaillé indépendant retrouvé.

## Laboratoires
12 profils ×3 graines×4 durées 1/30/90/365 j =144 exécutions, 17496 jours logiques avant variantes ; 1825 exploratoire. Varier seed, politique, rythme, comparer hashes, événements, obligations, garde, budget et trajectoires, CPU/mémoire/taille. Paix durable n'est pas échec.

## Scénarios de recette
Pas de fuite ni mutation en lecture ; fork préservé ; replay continu/segmenté/reprise ; conservation et non-régression ; protection anti-blocage, seuils de performance à définir.

## Référentiel validé conservé intégralement

# Autonomie, équilibrage et laboratoire — atelier 12
Validation globale du 10 décembre 2026 : recommandations transversales retenues. Pas de coefficients numériques définitifs.
- L1. Moteur décisionnel commun déterministe, Utility AI/planification/états v0.15 ; institutions autonomes, objectifs multiples et connaissances limitées ; contraintes de droit, moyens, mandats et temps séparées de l'utilité. Décision irrégulière représentable et traçable, invariants jamais contournés. Aucune IA générative obligatoire.
- L2. Équilibrage émergent, conditions initiales configurables, pas de quotas de guerre, factions, piraterie ou condamnation, ni correction cachée des stocks/pouvoir. Concentration, crise, paix durable et déclin légitimes hors violation ou blocage. Protections explicites de Port-Libre, continuité et anti-harcèlement ; seuils à spécifier/tester avant recette.
- L3. Simulation à niveaux de détail préservant identités, droits, obligations, causalité et résultats essentiels ; pas d'avantage de proximité joueur. Temps logique commun, ordre stable, RNG versionné, sauvegarde et rejeu ; exécution headless et comparaison par graines/cadences, aucun rendu requis.
- L4. Joueur filtré, observateur omniscient lecture seule, laboratoire forks isolés, administration interventions explicites auditées. Registre central des paramètres versionnés, invariants non désactivables ; pause globale, tick, avance bornée, prochain événement, snapshots, export, inspection et comparaison.
- L5. Laboratoire livré dès premier lot, chaque domaine ajoute inspecteurs, événements, diagnostics, scénarios, métriques. LAB-00 à 09 conservés ; LAB-07 institutionnel, LAB-08 campagnes ; serveur LAB-09 futur. Campagnes réception 1/30/90/365 jours, >=3 graines ; 1825 jours exploratoires. Mesurer CPU/mémoire/taille/latence et erreurs, distinguer alerte d'équilibrage et invariant bloquant.
- L6. Livraison par lots avec dépendances, migrations, tests unitaires/intégration/headless et parcours joueur mobile/hors ligne ; aucune nouvelle fonctionnalité déclarée livrée avant recette. Seuils de performance à établir sur référence mesurée ; rapport et reproductibilité requis. Préparer v0.18 sans anticiper serveur.

Statut : conception validée, non livrée. Synthèse normative thématique ; voir [référentiel v0.17](INSTITUTIONAL_WORLD.md) et [spécification](../specs/V0.17.md). Mêmes règles joueur/PNJ hors protections explicites, persistance, déterminisme, inspection et expériences isolées auditées.


## Limites
Aucun test exécuté. Les maquettes sont pédagogiques et les reconstitutions ne valent pas transcription originale ; la spec et les arbitrages validés priment.
