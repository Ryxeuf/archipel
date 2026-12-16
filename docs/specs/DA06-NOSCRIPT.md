# DA-06 — Aide au démarrage de /play

Proposition du 16 décembre 2026. Vérifier la première livraison autonome sur un changement limité et réversible. Sans JavaScript, indiquer comment démarrer le jeu. Avec JavaScript, conserver le comportement actuel.

Réception : placer immédiatement après l’ouverture du body de play.html la balise suivante, sans autre modification du jeu.

`<noscript>Activez JavaScript pour jouer, puis rechargez cette page.</noscript>`

Le contrôle reception-noscript exige cette consigne à cet emplacement. Il doit échouer sur la base avant implémentation, puis réussir avec les quatre régressions locales. Il ne vérifie pas le rendu visuel. Le manifeste et le test sont administrés séparément du ticket. Cette PR prépare le contrôle uniquement. Aucune activation locale ni nouvelle version du jeu.
