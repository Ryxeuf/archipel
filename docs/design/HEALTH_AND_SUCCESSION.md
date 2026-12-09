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
