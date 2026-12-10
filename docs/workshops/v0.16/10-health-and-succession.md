# v0.16 — Atelier 10 : Santé, sauvetage et succession

**Archive reconstituée et enrichie**, pas transcription intégrale. Le référentiel Git est reproduit exactement ; il s'agit lui-même d'une synthèse thématique, non de la liste complète d'origine. Les laboratoires et situations sont reconstitués ou nouveaux. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/HEALTH_AND_SUCCESSION.md) · [Spécification](../../specs/V0.16.md) · [Plan de recette](../../specs/V0.16_TEST_PLAN.md).

## Intention et situation
Un marin incapacitant nécessite assistance et convalescence ; le capitaine ne peut temporairement tenir son poste.

## Mécanismes, discussion et arbitrages
Blessures localisées, gravité et limitation fonctionnelle, soin réel, secours et disparu distincts, incapacité temporaire commune, mortalité définitive reportée, continuité par mandats et remplacement sans transfert de personne/patrimoine/connaissance. Succession hybride et séquelles avancées ultérieures.

## Laboratoire à reproduire
Capacité de travail 0 pendant incapacité, compétence conservée 60 ; soins de fixture nécessitent soignant disponible et 1 fourniture, temps selon recette. Varier disponibilité, capacité de transport et stock ; observer progression de convalescence selon règle reçue, pas de durée fixe inventée. Comparer remplacement de poste et changement d'identité.

## Scénarios de recette
Sauvetage sans capacité impossible ; soins réels, personne ne disparaît pas ; aucune mort définitive ; remplacement opérationnel conserve identité ; reprise possible sans paiement magique ; historique conservé.

## Référentiel validé conservé intégralement

# Santé, sauvetage et succession — atelier v0.16 n°10

Statut : conception validée le 9 décembre 2026 ; non implémentée. 71 principes recensés dans l'atelier. Synthèse normative regroupée par thème (pas transcription mot à mot). Les arbitrages de périmètre priment sur les propositions antérieures. Voir [spécification](../specs/V0.16.md) et [recette](../specs/V0.16_TEST_PLAN.md).

## 1. Règles et conséquences

Santé v0.15, état général/blessures/capacités/fatigue/psychologie/besoins distincts, jauge synthétique, zones fonctionnelles simplifiées. Blessures causales combat/travail/exploration/environnement, entités avec origine/gravité/localisation/historique, gravité distincte limitation, pas double comptage. Compétences conservées, activités adaptées, stable/évolutive/récupération, aucune aggravation arbitraire.

## 2. Règles et conséquences

Assistance/stabilisation/traitement/convalescence/réadaptation distincts et temporels ; compétence soins générale, pratique/formation, ressources/équipements économiques, réservations ; assistance autonome, à bord selon moyens, établissement réel, pas de guérison automatique au port. Résolution blessure distincte récupération, reprise progressive, séquelles/réadaptation futures, reconversion, apparence historique sans malus esthétique.

## 3. Règles et conséquences

Sauvetage générique, occupants indépendants du navire, naufragés localisés, disparition observée distincte du décès confirmé. Moyens réels et capacité, liaisons communes, tiers réels, pas de spawn secours garanti ; activité professionnelle financée, relations par faits.

## 4. Règles et conséquences

Compte/personnage/organisation distincts, patrimoine non attaché automatiquement au compte ; incarnation/commandement/gestion distincts, changement éventuel conserve état et connaissances. Succession opérationnelle/hiérarchique/organisationnelle/patrimoniale distinctes, remplaçants désignables, aucun transfert de compétences. Héritage futur biens/droits/obligations réels, pas de mémoire/réputation copiée, transmission par documents/enseignement, pas de duplication.

## 5. Règles et conséquences

Cadence biologique distincte, cycles de vie progressifs, retraite/reconversion, pas de dynastie obligatoire, familles séparées du combat. Décès futur conserve identité/histoire, réalité distincte de connaissance, conséquences persistantes. Continuité après perte matérielle, métier sans navire, reconstruction financée, politiques déléguées, protection absence sans invulnérabilité, mêmes règles hors exceptions explicites, UI/sauvegarde/lab et expériences isolées.

## 6. Règles et conséquences

Six arbitrages : en v0.16 incapacité temporaire pour tous, aucune mort définitive ni séquelle permanente ; long terme mortalité commune avec succession/continuité ; personnage principal maintenu, modèle hybride préparé ; séquelles rares et réadaptation futures ; vieillissement distinct configurable ultérieur ; reprise par travail/assistance réellement financés.

## 7. Contrats et réalisation

Contrats : Blessure(id, cause, zone, gravité, évolution, effets), Soin(id, patient, exécutant, recette, durée, réservation), Évacuation et localisation temporaire, SuccessionOpérationnelle. Pas de moteur d'héritage effectif. Pour naufragé sans secours immédiat, état de sauvegarde persistant avec chemin de reprise explicite sans mort ni apparition de ressources ; règle de jouabilité à spécifier/tester, distincte du sauvetage ordinaire.


## Limites
Les présentations et checklists intégrales originales n'ont pas été retrouvées. Aucun test exécuté ; les valeurs d'exemple ne sont pas des barèmes validés. Les arbitrages existants priment.
