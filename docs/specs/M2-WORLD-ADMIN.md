# M2 — administration du monde de test

23 décembre 2026, retour utilisateur. La capitainerie /admin dispose depuis
la version M2 d'une authentification Basic distincte. Le secret du compte
admin est créé dans le volume. Ne jamais le divulguer ou le versionner.

Depuis le serveur, commande de lecture du secret :
```sh
docker compose exec -T m2 cat /data/admin-invitation
```

La section Monde de test expose la graine privée active, la version de
géographie, la génération et le rapport temps réel / temps de jeu. La graine
est modifiable à la création d'un nouveau monde. Les paramètres structurels
et d'équilibrage restent fixes. La v2 demeure la seule géographie jouable.

## Réinitialisation explicite

- Saisir une graine de 1 à 64 caractères ASCII alphanumériques, tirets ou
  underscores, et le mot REINITIALISER. Le POST authentifié utilise /admin/state,
  avec la génération affichée pour refuser une répétition ou confirmation obsolète.
- Sous transaction d'écriture SQLite, sauvegarder le dernier état commis
  via l'API backup SQLite sur une deuxième connexion, vérifier integrity_check.
  La copie privée `world-before-reset-*.sqlite3` est dans le répertoire de la
  base, généralement /data. En cas d'échec de copie, ne rien modifier.
- Réinitialiser positions, inventaires, découvertes, passages, offres, recettes,
  messages, ressources, horloge et flotte. Conserver les identifiants de navigateur
  et incrémenter les révisions pour bloquer les anciens ordres. Recharger /play.
- Ne pas réinitialiser automatiquement au déploiement. La graine reste côté
  serveur. Les paramètres du monde survivent au redémarrage.
- L'archivage conserve les mondes précédents. Copier les archives vers un support
  externe si nécessaire. La restauration reste une opération de maintenance à
  qualifier dans MVP-11, aucune restauration automatique via l'interface.

## Réception

Tests sur base temporaire : accès anonyme et origine refusés, confirmation et
graine invalides, échec de sauvegarde sans mutation, archive cohérente, états et
ressources remis à zéro, refus du rejeu et d'une génération obsolète, même identité
au redémarrage de partie, graine privée persistante. Le test
test_reception_da07_57.py couvre ces conditions.

[Proposition de carte v3](../workshops/M2-WORLD/README.md) et suite de l'administration :
prévisualiser le monde, régler densité et distances lors de la création, compléter
la restauration, puis qualifer les réglages économiques.

Recette Chromium locale sur une base temporaire, largeur 390 et 1280 px :
authentification Basic, lecture des paramètres, choix d'une graine et confirmation
par le formulaire. Les deux opérations ont produit une archive et actualisé la
graine, sans erreur JavaScript ni débordement horizontal. [Aperçu de la
capitainerie](../workshops/M2-WORLD/capitainerie.png).
