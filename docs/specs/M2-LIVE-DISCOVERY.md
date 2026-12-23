# Découverte de Rochefer en navigation • 23 décembre 2026

Rémy signale un port apparu après son dépassement et des rafraîchissements
perceptibles. Sur la base #136, la carte suit la projection locale à chaque
image. Le serveur avance le trajet environ chaque seconde. Le relevé à
600 ms ne transmettait aucune découverte. Le prochain échange complet
après 4,5 s (en pratique environ 4,8 s) révélait les lieux et le brouillard
par lots. À 24 u/s le navire parcourt 115 u en 4,8 s pour une vision de 65 u.

Le serveur place le compteur de découvertes confirmé dans la présence privée.
Le relevé du capitaine le transmet sans lire l'atlas complet. Un compteur
supérieur à celui de la carte déclenche la synchronisation filtrée existante
après les contrôles de révision, de trajet et de fraîcheur. Une réponse perdue
laisse le compteur disponible au relevé suivant. Aucun lieu n’est révélé par
prédiction. Les pairs ne reçoivent pas le compteur. La cadence en pleine mer
reste inchangée. Les nouveaux rectangles de brouillard complètent le tracé
Canvas en cache et les vaguelettes suivent les déplacements sous le pixel.

## Mesure locale

Chromium 390 × 844, base temporaire v3 premiers-vents standard. Placer un
capitaine neuf en (790,640) sans Rochefer connu, recharger puis tracer un cap
manuel vers (1100,640). À chaque image comparer le passage de displayedShip
à x=805 avec la première présence de p2 dans mapCache.points. Rochefer est
à x=870. Avant correction, 4136 ms et x=904,7 sur un passage. Après correction,
1134 à 1151 ms et x=832,5 à 832,9 sur quatre passages. L’intervalle maximal
entre images sur ces courts extraits varie de 18 à 40 ms après correction,
contre 56 ms sur le passage initial. Les fenêtres diffèrent en durée et ne
permettent pas de conclure sur les saccades d’un téléphone physique.

Les tests HTTP et réseau vérifient le signal et son traitement. Un réseau
lent, un passage tangent ou une simulation en retard peuvent encore décaler
l’apparition. Pour approfondir, mesurer les temps de rendu et de traitement
des synchronisations sur téléphone et comparer un envoi de changements
cartographiques à chaque relevé avec le coût des échanges complets.
