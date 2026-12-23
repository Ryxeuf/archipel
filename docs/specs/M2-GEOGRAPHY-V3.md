# Géographie v3 — archipels et administration

23 décembre 2026, reprise après fusion de #135. Rémy valide la mise en
œuvre de la [proposition](../workshops/M2-WORLD/README.md) et confirme que
les joueurs ne doivent pas saisir de mot de passe. Comptes utilisateurs
reportés après le MVP.

## Générateur et portée

- Le monde reste déterministe, généré à la demande côté Node. Les 3 ports
  et 9 lieux du départ viennent d'une définition commune geography.json.
  Port-Libre reste en (52,85). Les autres lieux sont répartis entre leurs
  véritables secteurs de 240 u. Les identifiants historiques sont conservés.
- Les régions de 6 × 6 secteurs peuvent être vides. Chaque région retenue
  contient un comptoir et 2 à 4 îles réparties autour d'un centre spatial
  déterministe, avec variation de position, d'orientation et de rayon.
  Les marges séparent les groupes et les éloignent du départ. Le comptoir
  garanti dans la bande 3000–3550 u préserve la mission maritime.
- Trois densités (faible, équilibrée, élevée) et trois espacements du
  groupe fondateur (80, 100, 125 %). La position du groupe de départ ne
  dépend pas de la graine ; les îles au-delà et les autres éléments
  aléatoires en dépendent. L'espacement ne modifie pas la taille des secteurs.
- À 100 %, distances entre les ports d'environ 690, 926 et 989 u.
  À 125 %, la plus grande reste inférieure à 1440 u. La limite du cap
  manuel v3 passe à 1440 u côté client et serveur, ce qui donne au débutant
  un accès direct à une destination contractuelle même sans navigateur qualifié.
  La v2 conserve 240 u. La caméra centrée conserve son échelle existante.
- La flotte commune Python lit les mêmes coordonnées. En v3 uniquement
  la vitesse marchande passe de 5 à 25 u par heure de jeu et le critère
  de coût de distance utilise 120 u au lieu de 20. Les prix et gains des
  contrats restent inchangés. Cette adaptation mérite une session économique
  prolongée. Les routes régionales peuvent rechercher jusqu'à 12 secteurs.
- V2 conserve exactement les résultats de génération de l'échantillon
  historique, ses coordonnées, son horloge et son fonctionnement.
  Aucun remaniement de la carte d'un capitaine existant.

## Capitainerie

Dans /admin, choisir la géographie v3, une graine, la densité et l'espacement.
La carte de prévisualisation exécute le même générateur dans un atlas jetable,
sans créer de capitaine ni de sauvegarde. Deux périmètres bornés : 13 × 13
ou 33 × 33 secteurs. La carte expose les lieux et mesures de densité ; elle
reste privée et ne transmet jamais ces informations au joueur.

Le choix ne devient actif qu'après confirmation de la réinitialisation.
La transaction de #135 archive le monde précédent, incrémente sa génération
et empêche le rejeu de ses anciens ordres. La migration des colonnes SQLite
ajoute les valeurs v2 aux anciennes bases, sans modifier l'atlas ou la
graine existants. La graine, la densité et l'espacement sont validés côté
serveur, jamais dictés par le navigateur joueur.

À partir de la graine premiers-vents, densité équilibrée et espacement
100 %, la prévisualisation de départ contient 20 lieux et environ 89 %
de secteurs sans île. La vue régionale contient 117 lieux et 90 % de
secteurs sans île. Ce sont des mesures de fenêtres bornées, pas des
garanties pour tout l'océan.

[Aperçu mobile](../workshops/M2-WORLD/admin-v3-mobile.png) ·
[Aperçu région étendue](../workshops/M2-WORLD/admin-v3-regional.png).

## Vérifications

- test_geography_v3.cjs : 45 combinaisons de graines et réglages, ordre
  d'exploration direct/inverse/répété, unicité, secteur propriétaire, densités,
  distances minimales, port de mission dans sa bande et caps fondateurs.
- test_geography_v3.py : migration du schéma v2, accès admin, limites de
  paramétrage, prévisualisation sans écriture, archive v2, rejet de l'ordre
  ancien, coordonnées identiques Node/Python, graine privée, deux capitaines
  sur un trajet v3 à 125 %, reprise après redémarrage, livraison unique et
  retour de Port-Libre avec bénéfice et provisions restantes.
- test_reception_da07_57.py : accès public y compris après mise en cache
  des identifiants Basic, protection de l'administration et reset.
- Chromium local, 390 et 1280 px : sélection v3, génération des deux vues,
  reset d'une base temporaire, entrée dans le jeu via le même navigateur
  puis profil sans identifiants. Aucun mot de passe joueur, aucun
  débordement horizontal et aucune erreur JavaScript.

Les 50 scripts M2 doivent réussir. La recette de restauration complète,
le téléphone physique et l'économie sur une session humaine prolongée
restent à qualifier. Les biomes, monstres et contours physiques des îles
restent hors périmètre, la géographie actuelle utilise les marqueurs
illustrés du client existant. Aucun reset de production n'est exécuté
par la livraison.
