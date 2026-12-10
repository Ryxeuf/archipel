# v0.18 — Atelier 12 : Équilibrage, simulation à grande échelle et laboratoire

**Nouvelle présentation détaillée**, rédigée maintenant sur la base de la validation globale ; jamais présentée auparavant sous cette forme. Exemples et laboratoires pédagogiques, non exécutés ; les paramètres nouveaux ne sont pas des arbitrages individuels de Rémy. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/MISSION_SIMULATION_AND_BALANCE.md) · [Spécification](../../specs/V0.18.md).

## I. L'équilibrage doit mesurer le monde, pas remplir le tableau de missions
Une région prospère peut n'avoir aucune commission publique pendant une période. Une pénurie peut créer plusieurs besoins sans financement. Un transport peut échouer et une information être invendable. Ce sont des résultats possibles, non des anomalies par définition. Le laboratoire doit distinguer état légitime, dérive d'équilibrage et violation d'invariant. Réutiliser LAB-00–09, moteur déterministe, horloge commune, sauvegarde/rejeu et séparation joueur/observateur/lab/admin.

## II. Indicateurs et critères
| Domaine | Mesures |
| --- | --- |
| Besoins | Réels/perçus, non satisfaits, couverture attendue, causes |
| Offres/contrats | Actifs, périmés, engagements, délais, résultats partiels/négatifs |
| Finance | Fonds libres/réservés, droits, paiements, dettes, coûts/marges |
| Transport | Trajets, capacité, lots, gardes, pertes, retards |
| Exploration/services | Couverture, effort, tâches, moyens et réception |
| Information | Racines, copies, contradictions, fraîcheur et diffusion |
| Courrier | Files, délais, tentatives, pertes, réception/traitement |
| Autonomie | Candidats, rejets, retries, affectations, blocages |
| Technique | Temps de tick, p50/p95/max, CPU, mémoire, taille sauvegarde, graphes, hash |

Invariants P0 : quantité, identité, garde et droits conservés ; aucun fonds gratuit, double résultat, paiement, réservation incompatible ou création de cible à acceptation ; provenance et indépendance de sources, connaissance limitée ; délais, versions et mandats respectés ; horloge commune, déterminisme et reprise. Les protections Port-Libre et continuité héritées restent obligatoires. Aucun quota de missions, taux de réussite ou cible de diversité imposé. Seuils de performance fondés sur mesures machine cible, non chiffres fictifs.

## III. Modes et outils
Joueur : projection limitée, commandes normales. Observateur : vue complète lecture seule. Laboratoire : fork isolé par défaut, paramètres versionnés, snapshots, pas à pas, avance bornée, prochain événement, comparaison A/B et export. Administration : intervention explicite confirmée et auditée sur original, acteur/date/motif/avant-après, toute source/puits déclaré. Aucune commande ne prétend implémenter une règle future.
Inspecteurs : graphe besoin/objectif/offre/contrat, réservations et paiements, lots et gardes, zones connues/couvertes, prestations et postes, provenance et cartes, messages et files, licences, décisions et mandats, projections et fuites. Chaque lot livre son instrumentation et scénarios ; L01/L02 transversaux dès A/G.

## IV. Campagnes
12 profils : prospérité sans nouvelles offres, pénurie, rupture fournisseur, concurrence, faillite commanditaire, transport avec avarie, exploration négative, sauvetage, rupture relais, rumeur erronée/correction, marché informationnel, absence/délégation. 3 graines minimum (101/202/303 proposées), 4 durées obligatoires (1/30/90/365 j). 144 exécutions, 17 496 jours logiques cumulés hors variantes. 1825 j exploratoires sur référence et rupture prolongée. Comparer continu/segmenté/reprise/accéléré/headless/rendu à mêmes entrées ; hash canonique état métier/journal, exclure mesures murales et rendu. LOD éloigné doit conserver effets essentiels et invariants, divergence documentée/corrigée.
Rapport : version, seed, config, snapshot initial, commandes, durée logique/murale, état final, hash, violations, métriques, limites. Tests unitaires, intégration, fixtures et parcours joueur mobile/offline. Aucune campagne déclarée passée avant exécution.

## V. Laboratoires
### L1 — Matrice de campagne
Entrées profils P=12 (1–20), graines S=3 (1–10), durées [1,30,90,365], variantes V=1. Exécutions=P×S×4×V=144 ; jours=P×S×486×V=17496. Ajouter 1825 exploratoire à deux profils sur trois graines : 6 exécutions, 10950 jours supplémentaires. Varier profils, graines, durées et variantes ; estimer coût mural seulement après mesure réelle de débit. Aucun temps de calcul annoncé sans benchmark.
### L2 — Rejeu et interruption
Snapshot S0, seed/config/version identiques, commandes C1..Cn ; exécuter continu, pas horaires et sauvegarde/reprise pendant paiement, garde ou réception. Comparer hash canonique et invariants ; si divergence, retrouver premier événement divergent, cause et version. Varier points d'arrêt et cadence, aucun résultat préjugé.
### L3 — Observatoire pédagogique
100 besoins, 55 résolus sans commission, 25 via commission, 20 non résolus ; proportions 55/25/20 % illustratives, non cibles. Varier financement, délais et capacité de transport ; afficher catégories exclusives selon définition, retards, dettes et besoins bloqués. Distinguer hausse de besoins d'une duplication involontaire d'offres.
### L4 — Perturbation A/B
Fork d'une même sauvegarde. Référence sans intervention, variante rupture d'un relais à J10 via commande typée et audit. Mesurer messages retardés, contrats expirés, alternatives, coût, dette et trajectoire. Comparer seulement mêmes entrées hors intervention ; vérifier original inchangé. Toute création/retrait administratif de bien déclaré source/puits.

## VI. Arbitrages proposés sous validation globale
- Moteur unique, headless, horloge et RNG contrôlés, idempotence.
- Joueur/observateur/lab/admin distincts, lecture sans mutation, fork par défaut, audit.
- Métriques descriptives, invariants bloquants, aucune correction cachée ni quota.
- 1/30/90/365 j ≥3 graines, 1825 exploratoire, seuils après mesures.
- Recette avec v0.14–17, migrations, mobile/offline et parcours indépendants ; version/tag seulement à livraison.

## VII. Scénarios de réception
| Cas | Résultat attendu |
| --- | --- |
| Monde prospère sans offres | Valide si causalité réelle |
| Pénurie non financée | Aucun fonds créé |
| Concurrence et reprise | Aucun doublon |
| Rupture relais | Retards réels, pas réception fictive |
| Rumeur corrigée | Provenance et délais conservés |
| Lecture laboratoire | Aucun état muté |
| Fork et injection | Original intact |
| Commande admin joueur | Refus |
| Rejeu | Hash métier identique |
| Migration ancienne | Acquis et gains conservés |
| Mobile/offline | Parcours autonome |
| Continuité Port-Libre | Protections héritées respectées |


## Référentiel consolidé reproduit intégralement

# Équilibrage et laboratoire — v0.18

Validation globale atelier 12 ; approfondissements proposés.
L1. Moteur unique, horloge logique, RNG versionné et commandes idempotentes, pas de dépendance au rendu. Réutiliser LAB-00–09, inspecteurs et tests dès premiers lots ; distinguer joueur, observateur lecture seule, expérience isolée et admin audité.
L2. Invariants : identité/quantités/garde/capacité/fonds/obligations conservés, pas de double résultat ni paiement, source commune non corroboration indépendante, connaissance limitée, échéances et versions respectées, aucun objectif sans cause ou initiative réelle.
L3. Métriques : besoins réels/perçus, couverture, offres actives et obsolètes, délais, résultats partiels/négatifs, coûts, dettes, cargaisons, latences courrier, pertes, diffusion et croissance des graphes, décisions et blocages. Ne pas imposer proportion de missions ni taux de réussite.
L4. Campagnes headless 1/30/90/365 jours >=3 graines, 1825 jours exploratoires ; comparer continu/segmenté/reprise/rendu/cadences, mesurer CPU/mémoire/latences/taille ; seuils fondés sur mesures et non chiffres fictifs.
L5. Scénarios de pénurie, prospérité, concurrence, faillite, rupture de route, retard, perte de courrier, rumeur erronée, secours, sous-traitance, absence joueur et missions anciennes. Injection sur fork par défaut, commande admin explicite et audit, aucun contournement silencieux des invariants.
L6. Recette intégrée avec v0.14–17, migration sauvegarde réelle, HTML autonome mobile/offline, jeu sans missions obligatoires, parcours marchand/explorateur/indépendant, Port-Libre et continuité héritée. Aucun tag/version avant livraison, rapports reproductibles, v0.19 préparée sans implémentation.

Statut : conception non implémentée. Détails nouveaux délégués, à éprouver en recette ; aucun chiffre de laboratoire n'est une mesure. Voir [référentiel](EMERGENT_MISSIONS.md), [spécification](../specs/V0.18.md).


## Limites
Aucun test de moteur exécuté. Laboratoires à reproduire, non interfaces intégrées au jeu. Les règles validées des versions précédentes et la spécification priment.
