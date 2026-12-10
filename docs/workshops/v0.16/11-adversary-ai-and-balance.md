# v0.16 — Atelier 11 : Autonomie adverse, équilibrage et laboratoire

**Archive reconstituée et enrichie**, pas transcription intégrale. Le référentiel Git est reproduit exactement ; il s'agit lui-même d'une synthèse thématique, non de la liste complète d'origine. Les laboratoires et situations sont reconstitués ou nouveaux. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/ADVERSARY_AI_AND_BALANCE.md) · [Spécification](../../specs/V0.16.md) · [Plan de recette](../../specs/V0.16_TEST_PLAN.md).

## Intention et situation
Une région peut rester paisible, voir émerger des adversaires ou connaître une crise de trafic indépendamment du joueur.

## Mécanismes, discussion et arbitrages
Moteur décisionnel v0.15, mêmes règles pour tous, difficulté émergente et protections explicites, aucun quota ni scaling automatique. Laboratoire omniscient séparé du joueur, interventions auditées sur fork, campagnes headless.

## Laboratoire à reproduire
Campagnes de référence 12 profils ×3 graines×3 durées (1/30/90j)=108 exécutions, 4356 jours logiques avant variantes. Varier seed, politique, rythme, comparer hashes continu/segmenté/reprise ; mesurer stocks, pertes, délais, blessures, CPU/mémoire. 365j exploratoire dans v0.16. Aucun chiffre n'est résultat de test.

## Scénarios de recette
Monde sans joueur évolue ; paix durable acceptable ; aucun navire ennemi généré pour difficulté ; projection filtrée ; fork original intact ; replay et non-régression ; protections anti-blocage à valider avant livraison.

## Référentiel validé conservé intégralement

# Autonomie, équilibrage et déterminisme — atelier v0.16 n°11

Statut : conception validée le 9 décembre 2026 ; non implémentée. 73 principes recensés dans l'atelier. Synthèse normative regroupée par thème (pas transcription mot à mot). Les arbitrages de périmètre priment sur les propositions antérieures. Voir [spécification](../specs/V0.16.md) et [recette](../specs/V0.16_TEST_PLAN.md).

## 1. Règles et conséquences

Moteur décisionnel v0.15 commun, pas d'IA par profession ; niveaux stratégique/économique/tactique/opérationnel/réactif. Objectifs, valeurs, connaissances, contraintes et moyens réels ; pas d'omniscience, risque réel/perçu, erreurs contextualisées, profils émergents, richesse non unique objectif, reconversion. Intentions extensibles, mémoire d'expériences, compétence/connaissance/comportement distincts, inertie et urgence, coopération sans fusion des intérêts.

## 2. Règles et conséquences

Navires à compromis, équipages limités par moyens ; difficulté émergente sans adaptation invisible, paramètres initiaux solo, mêmes règles hors protections. Piraterie dépend du trafic réel, adaptation routes, aucun quota ; crises et déclin possibles, résilience par ressources/opportunités sans injection cachée ; Port-Libre protection et reconstruction financées ; richesse sans plafond arbitraire, monopoles contestables, transitions professionnelles observées.

## 3. Règles et conséquences

Moteur sans LLM ; enrichissements génératifs facultatifs futurs, aucune mutation directe. Niveaux détail distincts rendu, identité/patrimoine/engagements préservés, pas de biais selon proximité, exécution sans UI. Déterminisme version/config/seed/entrées, RNG séparé par domaine/événement, snapshots et rejeu, comparaison d'états.

## 4. Règles et conséquences

Modes joueur/observateur/admin distincts ; lab transversal, pause/accélération/pas/événement, inspecteurs personnages/navires/organisations/établissements et décisions (candidats, scores, contraintes), interventions contrôlées, copies isolées par défaut, audit et comptabilité. Registre paramètres versionné, invariants non désactivables, comparaisons par graines, anomalies distinctes d'états impossibles, contrôle automatisé conservation, observatoire global.

## 5. Règles et conséquences

Tests sans joueur, multi-graines/durées, continu/accéléré/fractionné/rechargé, stress crises/pénuries/captures/concentration ; invariants et continuité bloquants, seuils après mesures, anti-abus, protections explicites, configuration/expérience/migration séparées, préparation serveur sans serveur, lots dépendants et recette, reports conservés, documentation avant implémentation.

## 6. Arbitrages

Arbitrages : décision déterministe v0.16 et génératif facultatif ultérieur ; difficulté émergente paramétrable initialement ; régulation économique émergente avec protections explicites ; lab dès premier lot ; 1/30/90 jours sur au moins trois graines, longs complémentaires.

## 7. Règles et conséquences

Ne pas confondre absence de crise et succès de simulation. Le laboratoire doit détecter impossibilités et mesurer dérives, non corriger secrètement le monde. Optimisation distante seulement après preuve d'équivalence fonctionnelle sur scénarios communs.


## Limites
Les présentations et checklists intégrales originales n'ont pas été retrouvées. Aucun test exécuté ; les valeurs d'exemple ne sont pas des barèmes validés. Les arbitrages existants priment.
