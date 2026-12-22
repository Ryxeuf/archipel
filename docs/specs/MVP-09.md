# MVP-09 — Rencontrer un capitaine et commercer au quai

Recette automatisée commencée le 22 décembre 2026 sur M2. Référence `a3562fc`
(#131), code qualifié `0633ee3` (#132). Les profils Chromium et les mondes SQLite
sont jetables. Aucune intervention sur un monde de production.

## Ce qui manquait

Sur la référence, deux profils partent du même mouillage avec 120 PO, 18 vivres
et 4 bois chacun. Le menu contient déjà la radio et le dépôt au quai. La vente
de cinq vivres pour 30 PO donne bien 150 PO et 13 vivres au vendeur, 90 PO et
23 vivres à l'acheteur. Les navires cyan et les personnages à terre sont dessinés.
Le clic sur la carte sert au cap, sans interaction avec un navire.

Après séparation, aux abscisses −61 et 181 sur le même parallèle, les profils
reçoivent toujours leurs émissions réciproques. Le serveur envoie aussi des
positions jusqu'à 160 unités, même quand la vigie n'en voit que 65. L'ancien
quai libère la place des vivres réservés, ce qui expose à une surcharge au retrait.

## Règles jouables

- **Rencontre.** Le bouton Radio indique le nombre de capitaines en vue. Cliquer
  ou toucher un navire cyan ou son nom ouvre le panneau sur ce capitaine.
  La liste permet de choisir entre navires superposés. On peut continuer à
  naviguer, fermer le panneau ou retourner sur la carte sans annuler le cap.
- **Portée.** La vigie de l'observateur détermine les coordonnées accessibles
  dans les états complets et les échantillons. Une présence expire après sept
  secondes sans synchronisation complète. Le trajet persistant continue.
  Le lieu à terre et la case sont transmis uniquement entre joueurs sur la
  même île. Aucun cap, stock personnel, contrat ni carte du voisin ne circule.
- **Radio.** Émission publique locale, y compris au mouillage. Les deux navires
  doivent se voir. Sélectionner un destinataire à l'écran ne rend pas la
  diffusion privée. Le serveur fixe l'auteur par la session et mémorise les
  auditeurs à l'envoi. À la lecture et au rejeu, il revérifie la portée.
  Les nouveaux arrivants n'entendent pas le passé. Un ancien auditeur qui
  revient à portée peut retrouver les messages qui lui étaient destinés.
  Réception au prochain état complet, normalement sous cinq secondes en mer.
- **Limites.** Une ligne de 1 à 200 caractères, quatre émissions par capitaine
  en dix secondes. Les contrôles et les caractères de formatage invisibles
  sont refusés. Les 20 derniers messages autorisés sur cinq minutes sont
  affichés en texte brut. SQLite conserve au plus 100 émissions pour le monde.
  Les anciens messages sans audience connue sont exclus. Les nouveaux reçus
  conservent uniquement des identifiants pour la radio et les voisins.
- **Modération.** Sélectionner le capitaine puis Masquer ou Réécouter. Le choix
  reste dans ce navigateur pour ce profil (100 identifiants maximum). Signaler
  marque un message consultable pour la capitainerie. Dans `/admin`, Retirer
  efface son texte via `POST /admin/state`, protégé par l'accès administrateur
  et le contrôle d'origine existants. L'enregistrement vide compte encore pour
  la cadence. Le retrait prend effet à la prochaine actualisation.
- **Quai.** Débarquer à Port-Libre, Boisvert ou Rochefer. Choisir vivres, bois
  ou fer, 1 à 99 unités, prix total de 1 à 999 PO. Le lot initial proposé reste
  cinq vivres pour 30 PO. Dépôt, retrait et achat présentent un récapitulatif.
  Refuser ferme la confirmation et laisse le lot accessible aux autres.
  Un acheteur peut aussi ignorer le lot. Une offre par vendeur, publique au
  quai concerné. Ni vente en mer ni envoi privé. Un accord radio ne garantit
  donc pas que le correspondant sera le premier acheteur.

## Économie et reprise

Le démarrage ajoute les colonnes manquantes de manière additive. Les anciens
lots conservent leur prix et leurs cinq vivres déjà débités. La réservation
est maintenue pour que le vendeur puisse fermer son navigateur. Il garde
une place en cale pour récupérer le lot. Le calcul inclut les pièces et la
réserve de vivres. Un retrait ou un rembarquement enregistré rend exactement
le lot encore présent. Il n'y a pas d'expiration automatique.

`BEGIN IMMEDIATE` sérialise les ordres. Le simulateur reprend les marchandises,
les pièces et le budget confirmés, contrôle les aménagements, la coque et les
coûts du chantier, puis applique les ordres d'équipage et de marché. Le serveur
relit le lot par identifiant et port après ces actions et vérifie vendeur,
solde et place réelle. Un acheteur ne transmet aucun prix de remplacement.
Suppression du lot, débit, chargement, créance du vendeur et reçu sont validés
ensemble. La prochaine synchronisation ou reprise du vendeur consomme sa créance
une seule fois. Avant cette reprise, compter aussi les créances et les lots en
réserve pour calculer les totaux du monde.

Le dernier couple ordre et révision permet de récupérer un reçu après perte
HTTP. Un ordre plus ancien reçoit un conflit, le joueur reprend la version
confirmée. Un redémarrage conserve le registre des lots, les créances, l'état
et le dernier reçu. Une coupure avant enregistrement du départ laisse le lot
au port. Une vente validée avant le retrait est définitive.

## Commandes depuis la racine

Python 3.11+, Node 20+, Chromium et ChromeDriver compatibles dans le PATH.
La vérification E2E lance les variantes avec et sans diagnostics, la traversée
courte et le parcours à trois. Les mesures longues restent hors des seuils CI.

```sh
python3 -B archipel-m2/multiplayer/test_social_http.py
python3 -B tools/verify.py m2
python3 -B tools/verify.py e2e
python3 -B archipel-m2/multiplayer/test_perf_chromium.py --encounters
python3 -B archipel-m2/multiplayer/test_perf_chromium.py --voyage 64 --social
python3 -B archipel-m2/multiplayer/test_perf_chromium.py --voyage 3600 --social
```

## Preuves

- **Déterministe.** 48 suites M2 locales et [CI du code](https://github.com/Ryxeuf/archipel/actions/runs/51190786105)
  réussies. HTTP réel, horloge contrôlée et SQLite. Migration de l'ancien
  schéma, entrée et sortie de portée, auteur, auditeurs, bornes, signalement,
  retrait, rejeu, refus et courses achat/achat et achat/retrait. Le test GEO
  vérifie les deux API à environ 71 unités, puis la confidentialité de la
  position à terre après rapprochement. Le marché, les contrats, l'indice du
  Récif des Sables 150, la reprise et la navigation restent couverts par M2.
- **Chromium.** Trois sessions indépendantes. Le troisième navire sort de
  portée, les deux premiers se sélectionnent à la souris et au toucher,
  échangent un message et sa réponse, naviguent panneau ouvert puis se
  séparent. Seul l'un découvre Boisvert. De retour à terre, refus puis achat
  de deux bois pour 17 PO. Réponse écartée après validation, coupure réseau,
  reprise et rechargement volontaire des deux profils. Soldes 137 et 103 PO,
  bois 2 et 6. À trois au même quai, deux acheteurs pour un second lot.
  Un seul obtient les deux bois. Totaux inchangés de 360 PO, 12 bois et
  54 vivres. Trente ouvertures et fermetures sans nouvelle boucle ni
  accumulation d'écouteurs. Le cadre de navigation conserve ses dimensions.

## Mesures comparables

Chromium Headless Shell et ChromeDriver 156.0.8078.129, 1280 × 800 et
390 × 844 émulé. Deux répétitions de 64 s par version, alternées sur le même
hôte partagé, en parallèle de qualifications longues sur des bases séparées.
Pour reproduire la référence, utiliser une copie de `a3562fc` et y copier
uniquement le pilote `test_perf_chromium.py` de `0633ee3`. Exécuter dans
chaque version la commande `--voyage 64 --social` ci-dessus. Deux contextes
naviguent de concert, se séparent, changent de vue, reviennent et soumettent
un message chacun toutes les huit secondes. CDP simule successivement des
latences de 180, 420, 40 et 240 ms, avec coupure de deux secondes. Les ventes
répétées commencent après les premières 64 s.

| Profil et version | FPS en navigation | P95 image max. | P95 dessin max. | Requêtes | Corps HTTP en octets |
|---|---:|---:|---:|---:|---:|
| Bureau #131 | 59,99 | 16,8 ms | 1,2 ms | 230 | 442 789 |
| Bureau #132 | 59,99 | 16,7 ms | 0,8 ms | 226 | 453 895 |
| Mobile émulé #131 | 59,96 | 16,8 ms | 1,1 ms | 230 | 485 376 |
| Mobile émulé #132 | 59,96 | 16,8 ms | 0,8 ms | 227 | 458 021 |

Les diagnostics PERF-01A/B/C mesurent les intervalles pendant le trajet actif,
carte visible. FPS calculés sur la somme des intervalles. P95 maximal des deux
répétitions et cumuls réseau hors en-têtes et chargement de la page. Aucun
pas interpolé du voisin supérieur à quatre unités à moins de 100 ms d'écart.
Les corps passent de 928 165 à 911 916 octets au total (−1,8 %), avec +2,5 %
sur bureau. Deux essais et un réseau simulé ne démontrent pas de gain durable.
La boucle de 600 ms, les échantillons de position et le rendu de #131 restent
en place. Les listes sont remplacées seulement quand leur contenu change.

### Endurance partielle

Deux sessions de 3 600 s ont été lancées. La déconnexion de l'environnement
local et l'échec de sa reconnexion empêchent de vérifier la fin des deux
sessions et le contrôle SQLite terminal. Seuls les relevés récupérés avant
la coupure sont retenus, sans additionner les deux durées.

- Version de travail avant les derniers ajustements de cale et de reçu,
  896 s observées, 14 ventes alternées validées, aucun saut supérieur à
  quatre unités, P95 maximal de 16,8 ms.
- Code poussé `0633ee3`, 384 s observées, six ventes alternées validées.
  Les profils bureau et mobile émulé ont respectivement 59,98 et 59,97 FPS,
  P95 maximal 16,8 ms, aucun saut supérieur à quatre unités. Après collecte
  mémoire, 172 à 177 écouteurs, moins de 2,13 Mo de tas JS par profil sur ces
  relevés. La stabilisation sur une heure reste à mesurer.

## Préparation de la recette humaine

Le point de départ se prête à une vérification simple. Avec quatre secondes
par heure de jeu et une ration par personne et par jour, les 18 vivres de
départ représentent 28 min 48 s en solo ou 14 min 24 s à deux à bord, hors
escales à terre, pêche et réapprovisionnement. Un marin coûte 30 PO à
l'embauche et 3 PO par jour de jeu. Le solde initial de 120 PO finance alors
30 jours de paie, soit 48 minutes actives sans autre dépense. La faim divise
la vitesse par deux. Il faut mesurer la valeur d'un navigateur et d'un pêcheur,
le bénéfice net d'un contrat et la possibilité de rentrer sans stock ni or.

Priorité proposée avant MVP-12, éprouver la restauration sur copie et les
règlements après une longue absence (volet MVP-11). Ensuite qualifier le
retour sûr et le ravitaillement avec MVP-10. Les gains annexes, notamment
les cartes, missions, aventures, combat et remboursements du chantier, exigent
encore des preuves complètes de provenance, de coût et de non-répétition.
La recette automatisée n'évalue pas la facilité à se retrouver sans consigne,
le plaisir de négocier ni les performances d'un téléphone physique. Deux
personnes devront jouer une heure, réaliser un bénéfice, améliorer leur
équipage ou navire et reprendre leurs parties, sans LAB.
