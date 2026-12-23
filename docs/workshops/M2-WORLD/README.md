# Nouveau monde de test · proposition du 23 décembre 2026

Retour de Rémy : les ports paraissent collés, la carte doit évoquer une mer
à explorer, avec des archipels distincts, dans l'esprit des jeux de navigation
et de commerce. Le besoin inclut une capitainerie capable de recréer le monde.

## Diagnostic

La v2 place les six lieux fondateurs dans le secteur 0,0 de 240 u. Les trois
ports sont à 107, 124 et 154 u les uns des autres (arrondis). Au-delà, chaque
région 4 × 4 contient une grappe côtière 2 × 2. Les secteurs habités reçoivent
1 à 3 lieux, parfois un comptoir. La variante expérimentale #15 réduit la
densité moyenne de 25 à 15 % de secteurs côtiers, sans réviser les ports fondateurs.
Le serveur conserve les positions par capitaine et les ports marchands.
Le générateur v2 reste indispensable à la lecture des anciennes sauvegardes.

## Proposition v3 — à qualifier avant activation

![Carte proposée, aperçu schématique en unités du monde](carte-v3.svg)

Exemple de région de départ dessinée à partir des coordonnées de
[carte-v3.json](carte-v3.json). La position de Port-Libre reste inchangée.
Disposition indicative, aucun asset définitif et aucune activation en jeu.

| Liaison | v2 (u) | Proposition v3 (u) | Temps à vitesse nominale 24 u/s |
|---|---:|---:|---:|
| Port-Libre – Boisvert | 107 | 690 | 29 s |
| Port-Libre – Rochefer | 154 | 988 | 41 s |
| Boisvert – Rochefer | 124 | 926 | 39 s |

- Trois groupes côtiers séparés par des étendues de pleine mer. Un port majeur
  ancre chacun des groupes. Les petites îles et récifs appartiennent à ces régions.
- Point de départ sûr, première découverte proche (Île des Brumes à environ 175 u),
  courtes distances locales puis traversées interrégionales plus longues.
- Des régions à plusieurs tailles, orientation et formes variées, avec des espaces
  maritimes vides. Les comptoirs isolés restent rares et économiquement motivés.
  Éviter la grille de points régulièrement espacés. Les profondeurs et dangers
  restent des extensions possibles.
- Générer côté serveur avec graine et version persistantes, séparant le choix
  des centres de région et les positions relatives. Définir les rayons, distances
  minimales et marges aux frontières via des règles déterministes. Une île ne
  doit avoir qu'un secteur propriétaire et un identifiant stable. Le nouvel atlas
  doit être identique quel que soit l'ordre d'exploration.
- La carte garde la distinction entre la découverte, un indice de mission et la
  connaissance du terrain. Les lieux réellement découverts seuls apparaissent.
- Les distances restent à qualifier avec les vitesses réelles, l'autonomie,
  l'horloge existante et le seuil manuel de 240 u. Un joueur débutant doit pouvoir
  atteindre un port indiqué par un contrat (caps intermédiaires ou guidage explicite)
  et faire un retour rentable. Ce test conditionne les valeurs finales.

## Administration

La capitainerie existante est exposée par Caddy à /admin, protégée par Basic.
Elle affiche capitaines, marchands, stocks, horloge et radio. La nouvelle
section Monde de test affiche la géographie et l'horloge actuelles, permet
de fixer la graine du prochain monde et de réinitialiser explicitement la
v2. Les identités navigateur sont conservées et les anciennes révisions
invalidées. Voir le [contrat d'exploitation](../../specs/M2-WORLD-ADMIN.md).

Prochain chantier : extraire les coordonnées des ports de Node, Python et
du démarrage client dans une définition de monde cohérente. Faire respecter
le versionnement de l'atlas par monde, vérifier les secteurs, routes, PNJ,
contrats, avances d'horloge, cartes et économie. Prévisualiser une graine
et recevoir les mesures de densité et de distance dans la capitainerie avant
d'activer v3 pour un nouveau monde. Les réglages structurels sont appliqués
à la création d'un monde, sans recalculer une carte existante.

La proposition est conservée en Git pour réception ultérieure. Aucun monde
de production n'a été réinitialisé et la v3 reste une proposition.
