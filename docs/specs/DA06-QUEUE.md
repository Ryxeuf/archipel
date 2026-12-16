# DA-06C — Ordonnancement autonome

16 décembre 2026. DA-06B : PR #39 fusionnée, issue #38 clôturée, CI #26 réussie, diff conforme ; preuves internes encore à examiner.

Trois modifications indépendantes du HTML, chacune limitée à un attribut aria-label, sans changement de comportement ni de version. Crew : priorité 80, aucune dépendance. Missions : priorité 90, aucune dépendance. Menu : priorité 100, dépend de Crew. Ordre attendu si les trois tickets sont importés ensemble : Missions, Crew, Menu. Le dernier ticket doit rester bloqué malgré sa priorité supérieure jusqu'à la livraison de Crew.

Libellés : Ouvrir le menu Équipage, Ouvrir le menu Missions, Ouvrir le menu du jeu. Préserver tous les autres octets. Trois contrôles de réception distincts, chacun doit échouer sur la base avant implémentation et réussir sur son candidat. Les quatre contrôles globaux restent obligatoires. Vérifier les diffs séparément. Ne pas modifier les contrôles par le worker.

Préparer les tickets sans label, fusionner la préparation après CI, puis rendre les trois tickets éligibles dans un même intervalle de synchronisation. Si l'import n'est pas simultané, ne pas conclure sur la priorité relative. Vérifier les journaux locaux, bases, ordre des publications et clôtures. Aucun test local exécuté lors de cette préparation.
