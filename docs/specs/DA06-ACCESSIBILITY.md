# DA-06B — Accessibilité du journal

Décision du 16 décembre 2026 : deuxième qualification autonome indépendante. DA-06A : PR #36 fusionnée, ticket #35 clôturé, CI réussie (run 49898343105), preuves locales encore à examiner.

Remplacer uniquement `<button id="playJournal" type="button">` par `<button id="playJournal" type="button" aria-label="Ouvrir le journal de bord">` dans play.html. Conserver tous les autres octets. Le nom accessible conserve le texte visible Journal. Aucun changement de comportement ni de version.

Le contrôle reception-accessibility exige exactement une occurrence de la nouvelle balise. Il doit échouer sur la base avec Missing accessible journal label in play.html puis réussir sur le candidat. Le contrôle ne prouve pas à lui seul la conservation de tous les octets : vérifier le diff final séparément. Les quatre contrôles globaux restent obligatoires. Aucun changement de play.html dans la préparation. Tests locaux et CI à confirmer.
