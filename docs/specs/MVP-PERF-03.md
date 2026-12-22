# MVP-PERF-03 — Fluidité de la navigation à deux

Mesures locales du 22 décembre 2026, #13 et PR #131. Référence `0116af1`, client
corrigé `41ae396`. Le serveur, SQLite, la géographie, les règles de navigation,
les messages HTTP et la fréquence des synchronisations restent identiques.

## Ce qui saccadait

1. **Navires voisins.** À 60 images/s, le capitaine voisin restait immobile
   entre deux mises à jour puis changeait de position d’environ 29 unités en
   une image. Le client dessinait directement le dernier échantillon. Le
   simulateur avance les traversées environ chaque seconde et la lecture à
   600 ms peut renvoyer deux fois le même point. Les PNJ suivent une horloge
   de quatre secondes et parviennent dans les états complets.
2. **Reprise.** Sur horloge contrôlée, un écart de huit secondes de marche
   laissait le rendu 192 unités derrière le serveur. Le recalage immédiat
   introduisait à son tour un recul de 72 unités au rejeu d’un reçu vieux de
   trois secondes. Les deux cas ont maintenant un test distinct.
3. **Limite de visibilité.** Après une coupure, la dernière coordonnée reçue
   sortait parfois du champ pendant une image juste avant la suivante. Une
   trace montre un écart de 59,36 unités entre les images 2 664 et 2 665.
   Une régression contrôlée reproduit cette sortie à 17 ms.

Le dessin, les états complets et le serveur ne présentent pas de coût périodique
comparable sur cette machine. Sur trois parcours Node de 1 024 secteurs v2
neufs (carré de −16 à 15 sur les deux axes), le p95 de `generate` seul
vaut 0,023 puis 0,013 et 0,003 ms. Cette mesure exclut les entrées/sorties.
Pas de modification de la génération, des chemins Canvas, des dimensions,
de la qualité, du DOM de navigation ou de la cadence pour ce chantier.

## Décisions et limites

- Le serveur conserve la position dans `W.ship`. Les échantillons ajustés
  de leur âge guident la prédiction, bornée à six secondes et à la destination.
  `displayedShip` calcule le point affiché. Les petits écarts gardent le
  rattrapage progressif existant. Un écart supérieur à 1,5 seconde de marche,
  hors ordre de barre en attente, recale le rendu. Cette marge dépasse le
  cycle habituel de deux lectures. Un reçu rejoué en retard sur le même cap
  attend la prochaine position fraîche pour corriger le visuel. Arrivée,
  arrêt et combat restent prioritaires. Un état complet hors séquence laisse
  le paquet initial en attente. L’époque de lecture protège les échantillons.
- Un segment par identité reçue et par flotte, sans prolongement au-delà de
  la dernière position. Durée de 1,2 s pour un capitaine et 4 s pour un PNJ.
  Un nouvel échantillon différent repart du point interpolé. Un doublon ne
  relance rien. Le marqueur peut donc être en retard sur le dernier point
  confirmé et s’immobilise en cas de silence. Aucune destination déduite.
- La portée est testée sur le point reçu avant tout dessin. Un navire hors
  portée est masqué immédiatement. Son dernier point dessiné peut servir
  de départ pendant 600 ms si le même navire redevient visible. Une absence
  dans la réponse efface le segment. La boucle existante anime aussi le trafic
  visible à l’arrêt jusqu’à la fin du mouvement. Aucun temporisateur ajouté.

## Protocole reproductible

Chromium Headless Shell et ChromeDriver 156.0.8078.129, Linux, Python 3.12,
Node 24.24, serveur HTTP local et base jetable. Deux profils indépendants,
1280 × 800 et 390 × 844 en émulation mobile, densité 1. Aucun téléphone
physique ni serveur distant testé. Le format mobile ne simule pas la puissance
du processeur, le GPU ou la chauffe d’un téléphone.

Depuis la racine avec Chromium et son pilote compatibles dans le PATH, chaque
commande crée son propre monde. Pour comparer une révision antérieure, garder
le script Chromium de la PR dans une copie de travail de cette révision.

```bash
python3 -B tools/verify.py m2
python3 -B tools/verify.py e2e
test_m2=archipel-m2/multiplayer/test_perf_chromium.py
python3 -B "$test_m2" --voyage 16 --solo desktop
python3 -B "$test_m2" --voyage 16 --solo mobile
python3 -B "$test_m2" --voyage 64
python3 -B "$test_m2" --voyage 64
python3 -B "$test_m2" --benchmark > /tmp/archipel-bench.jsonl
python3 docs/specs/perf_summary.py /tmp/archipel-bench.jsonl
python3 -B "$test_m2" --voyage 3600 > /tmp/archipel-heure.jsonl
```

Le parcours partagé alterne des caps de huit secondes, un départ commun,
une séparation est/ouest, le retour automatique, la carte globale et centrée.
De 32 à 48 s, Chromium simule des latences de 180, 420, 40 et 240 ms
avec deux secondes hors ligne. Les deux clients retrouvent Port-Libre
après la fenêtre de mesure. Le test vérifie les identités distinctes,
la progression, le mouvement visible du voisin et la persistance en SQLite.
Les fenêtres suivantes incluent des trajets plus longs vers l’est avec un seul
cap de retour. La CI ajoute le parcours de huit secondes et ne fixe aucun
seuil de temps, de mémoire ou de fréquence.

## Comparaison à charge identique

Deux passages de 64 s par version sans autre recette lancée en parallèle.
Chaque paire indique le premier puis le second passage. Durées en ms.
La sonde PERF-01 mesure les images en navigation, le rendu JS du Canvas,
l’application des états et les réponses décodées. Le parcours complète
ces mesures en mémoire par fenêtres de 64 s. Les séries navigateur JSON
donnent effectif, moyenne, médiane, p95, p99 et maximum. La simulation
donne effectif, moyenne, médiane, p95 et maximum.

| Indicateur | Bureau avant | Bureau après | 390 avant | 390 après |
|---|---:|---:|---:|---:|
| FPS | 60,00 / 59,99 | 60,00 / 60,00 | 59,99 / 60,00 | 59,99 / 60,00 |
| Image médiane | 16,7 / 16,7 | 16,7 / 16,7 | 16,7 / 16,7 | 16,7 / 16,7 |
| Image p95 | 16,8 / 16,7 | 16,8 / 16,7 | 16,8 / 16,8 | 16,7 / 16,7 |
| Image p99 | 16,8 / 16,8 | 16,8 / 16,8 | 16,8 / 16,8 | 16,8 / 16,8 |
| Tâches longues ≥ 50 ms | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Carte p95 | 0,6 / 0,6 | 0,6 / 0,5 | 0,6 / 0,6 | 0,6 / 0,6 |
| Application p95 | 2,7 / 3,0 | 3,4 / 5,5 | 2,3 / 5,2 | 5,8 / 3,3 |
| Positions médiane | 5,7 / 3,8 | 3,2 / 4,7 | 4,8 / 3,7 | 4,0 / 5,0 |
| Sync médiane | 13,2 / 11,2 | 14,7 / 17,1 | 16,6 / 13,4 | 12,1 / 14,3 |
| Corps HTTP cumulés (Kio) | 162,0 / 164,5 | 162,9 / 162,0 | 172,5 / 162,8 | 172,8 / 172,5 |
| Requêtes/s | 1,77 / 1,77 | 1,78 / 1,77 | 1,77 / 1,75 | 1,78 / 1,77 |
| Sync réussies sur 64 s | 21 / 21 | 21 / 21 | 22 / 21 | 22 / 22 |
| Positions réussies sur 64 s | 89 / 89 | 90 / 89 | 88 / 88 | 89 / 88 |
| Tâches du fil principal (%) | 9,7 / 10,9 | 9,3 / 9,0 | 8,5 / 9,6 | 8,3 / 7,8 |
| Tas JS retenu (Mio) | 1,61 / 1,56 | 1,61 / 1,68 | 1,61 / 1,59 | 1,69 / 1,67 |
| Recalages évalués sur 64 s | 118 / 118 | 119 / 118 | 118 / 116 | 119 / 118 |
| Écart joueur p95 (unités) | 2,23 / 2,27 | 2,38 / 2,12 | 1,99 / 9,56 | 2,40 / 2,25 |
| Pas du voisin en mouvement p95 (unités) | 31,03 / 30,70 | 0,46 / 0,44 | 31,26 / 30,97 | 0,49 / 0,51 |
| Pas du voisin > 4 unités | 44 / 43 | 0 / 0 | 43 / 43 | 0 / 0 |

Le pas est mesuré sur le marqueur réellement dessiné en coordonnées monde,
à moins de 100 ms du dessin précédent. Le p95 exclut les pas nuls à 10⁻⁶ près.
Les quatre unités servent à compter les grands écarts, sans seuil de CI.
L’écart du joueur est la distance à la référence lors de chaque appel de
réconciliation en mouvement, y compris les changements de cap et les écarts
nuls. Ce n’est pas une téléportation mesurée. La part de temps du fil
principal provient de TaskDuration, sans mesure du GPU.

Le gain porte sur la continuité du voisin, avec 189 pas non nuls avant
et 11 419 après. Aucun gain de FPS ou de tâches longues établi.
La simulation des deux joueurs, avec sérialisation, verrou et aller-retour
Node, passe en p95 de 3,47 / 3,09 à 3,57 / 3,11 ms. Les requêtes affectées
par la latence artificielle portent le p95 des positions entre 243 et 245 ms.
Le coût d’application varie sur seulement 21 ou 22 états par fenêtre,
jusqu’à 5,8 ms au p95. Les recalculs de mise en page restent du même ordre
(415–424 avant, 416–425 après). La cadence et la taille des messages ne sont
pas modifiées. Les corps émis et reçus passent de 677 688 à 686 305 octets
(+1,3 %, 451 à 454 requêtes avec les tentatives en panne, hors en-têtes).
Les variations d’arrivée et de reprise changent le nombre de lectures et
d’états complets dans la fenêtre. Aucune conclusion de capacité en charge.

Sur 16 s en solo le p95 image reste à 16,7 ms sur bureau et passe de 16,7
à 16,8 ms au format mobile. Chaque parcours compte 28 requêtes.

Le benchmark PERF-02 existant, quatre fois 60 s sur deux profils simultanés,
mesure de 59,89 à 60,00 FPS avant et de 59,92 à 60,00 après. Le p95 image
reste entre 16,7 et 16,8 ms avec carte centrée ou globale et sur les 16 384
cellules synthétiques. Le p95 du dessin reste entre 0,5 et 0,7 ms.
L’exploration naturelle varie légèrement (367 à 373 cellules). Ce sont les
médianes des huit p95 de segment du script historique.

## Une heure continue sur le client corrigé

Deux profils et un seul serveur pendant 3 600 secondes réelles, puis retour
automatique et vérification de la base. Les cinq premières et les cinq dernières
fenêtres complètes durent chacune 64 s, soit 320 s par groupe. Les totaux
incluent aussi la dernière fenêtre partielle de 16 s.

| Mesure | Bureau | Mobile émulé |
|---|---:|---:|
| FPS début → fin | 59,97 → 60,00 | 59,98 → 60,00 |
| Plus grand p95 / p99 par fenêtre (ms) | 16,8 / 16,8 | 16,8 / 16,8 |
| Intervalle maximal observé (ms) | 83,4 | 83,3 |
| Tâches longues, total / maximum (ms) | 6, 402 / 101 | 6, 408 / 89 |
| Plus grand pas observé du voisin (unités) | 1,62 | 2,02 |
| Tas JS retenu moyen début → fin (Mio) | 1,74 → 2,03 | 1,76 → 2,03 |
| Pic du tas JS avant collecte aux relevés (Mio) | 3,67 | 3,85 |
| Écouteurs après collecte, plage / fin | 159–161 / 159 | 159–161 / 159 |
| Requêtes / révision à 3 600 s | 6 339 / 1 134 | 6 339 / 1 178 |
| Cellules personnelles à 64 s → 3 600 s | 386 → 924 | 633 → 1 171 |

Six lieux connus chacun et aucune perte constatée au retour. Aucune erreur
JavaScript captée ni erreur dans la sortie d’erreur du serveur. Aucun pas du
voisin au-dessus de quatre unités. Sur 7 615 appels de simulation en marche,
médiane 1,85 ms, p95 3,18 ms et maximum 50,1 ms. Les treize appels incluant
au moins un secteur neuf ont une médiane de 2,48 ms, avec un maximum de
90,45 ms démarrage de Node inclus. Le processus Python qui héberge le serveur
et le test passe de 25,9 Mio résidents à 30 s à 27,6 Mio en fin de parcours,
avec 28 s CPU cumulées. Cette mesure exclut Node et les navigateurs.

Le tas retenu augmente modestement avec l’exploration puis varie autour de
2 Mio. Pas d’accumulation continue de marqueurs ou d’écouteurs observée.
La collecte explicite après chaque relevé limite les conclusions sur le rythme
naturel du ramasse-miettes. Les 80 premières secondes partagent la machine
avec la recette Chromium. Deux tâches longues du bureau surviennent dans
cette période. La cause de chaque tâche ponctuelle n’est pas isolée. Cette
recette automatisée ne remplace ni la vérification tactile physique, ni une
heure de jeu libre par deux personnes.

Pour compléter sur téléphone, joindre un monde de test isolé depuis le PC
et le téléphone avec deux profils distincts, ouvrir `/play?perf=1`, suivre
la même route puis se séparer et revenir à Port-Libre. Basculer la carte,
changer de cap au doigt, couper le réseau deux secondes et reprendre.
Exporter les relevés avant et après sur chaque appareil, avec modèle,
navigateur, densité, durée et conditions réseau. La sonde embarquée conserve
600 échantillons par série. Contrôler aussi les gestes et la chauffe en fin
de trajet, ainsi que l’absence de déplacement du cadre de navigation.
