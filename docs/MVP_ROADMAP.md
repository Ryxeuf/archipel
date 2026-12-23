# Roadmap active du MVP multijoueur

Objectif du 21 décembre 2026 — deux personnes ou plus, chacune avec son bateau, jouent
ensemble une heure dans le navigateur, découvrent, commercent, progressent et reprennent
leur partie. Cette page fixe l'ordre recommandé. [État et preuves](PROJECT_STATE.md) ·
[Critères A0–A5](specs/MULTIPLAYER_MVP.md) · [Recettes](DEVELOPMENT.md).

P0 empêche de jouer ou compromet les acquis. P1 rend la boucle intéressante.
P2 améliore l'expérience. P3 reste après le MVP. Tailles relatives estimées, une PR par ligne.
Les identifiants reprennent le cadrage existant. Les sujets ci-dessous en précisent la portée
pour M2. Ce sont des propositions locales. Aucune issue créée ou requalifiée.

## Terminé et vérifié sur les scénarios locaux

- Profils distincts, navigateur sans invitation, carte et mouvement, cap et arrêt,
  positions HTTP, reprise d'un trajet après redémarrage du simulateur.
- Génération v2, découverte et cartes personnelles, récolte commune, vente d'un relevé.
- Offre joueur de cinq vivres avec un seul bénéficiaire, rejeu immédiat et crédit unique.
- Mesures optionnelles #11, progression #100/#112 livrée dans #121. Ne pas les redévelopper.

## En cours de qualification

La preuve d’intégrité des récompenses et des dépenses hors marché reste partielle.
La session automatisée à deux a tenu une heure. Le téléphone physique et la recette humaine restent à éprouver. Aucun chantier distant en cours déduit des seules issues ouvertes.

| Ordre | Référence | Priorité | Taille | Gain attendu | Dépendance |
|---|---|---|---|---|---|
| 1 | MVP-07 · marché commun | P0 | M | Fusionné (#124), marché atomique | Aucune |
| 2 | MVP-06 · reprise | P0 | M | Fusionné (#125), reprise et rejeu | Scénarios du 1 |
| 3 | MVP-08 · première livraison | P0 pour le règlement, P1 pour le parcours | L | Validé (#126), contrat serveur et parcours | 1 et 2 |
| 4 | MVP-GEO-01 · suite de l'audit #14 | P1 | L | Fusionné (#130), carte individuelle | Repères du 3 conservés |
| 5 | MVP-PERF-03 · #13 | P1 | M | Qualifié à deux sur Chromium (#131), tactile physique à confirmer | Référence #12 et parcours stabilisé |
| 6 | MVP-09 · [rencontres](specs/MVP-09.md) | P1 | L | Radio locale modérable, lots et reprise à trois profils (#132) | Marché, visibilité et interpolation |

## Chantiers qualifiés

Les fichiers cités sont sous `archipel-m2/multiplayer/`. Rejouer `tools/verify.py m2`
pour chaque PR et `e2e` pour le navigateur. Les contrôles ci-dessous complètent ce socle.

### 1 · MVP-07 — Acheter sur un marché qui vient de changer

- **Point de départ.** `server.py:synchronize` applique les écarts de stock après les ordres.
  `crew.js:trade` évalue le lot sur la vue personnelle. À Port-Libre, A et B voient
  30 bois. A paie 55 PO pour cinq. À 25 bois, un achat actualisé coûte 60 PO.
  Avec son écran initial, B paie encore 55. Sur le dernier lot, un 409 recharge le jeu.
- **Portée.** Achats et ventes aux trois ports, prix existant de `sailing.js:price`,
  décision atomique sur stock courant, retour lisible dans `play.html`. Préserver les
  offres entre capitaines, les comptoirs et l'équilibrage. Aucun changement de monnaie.
- **Correction.** Les ordres de commerce transportent le port et le total affiché pour
  cinq unités. Le serveur lit le stock SQLite sous `BEGIN IMMEDIATE`, applique le prix
  existant et renvoie un résultat métier (HTTP 200), y compris en rupture. Un nouveau
  prix exige un clic explicite de confirmation. Une nouvelle variation exige une
  nouvelle confirmation. Les boutons sont bloqués pendant l'ordre et son rejeu.
  La révision et le reçu existants protègent la transaction contre une répétition.
  Aucun changement de schéma, de sauvegarde ou de formule de prix.
- **Tests.** Avant correction, `test_exchange_http.py` reproduit le débit de 55 PO
  et le HTTP 409 du dernier lot. Après correction, le même test vérifie achat et vente
  à prix périmé, refus sans débit, confirmation, stock, or et cale insuffisants, rejeu,
  reprise et conservation des quantités, dans les deux ordres d'arrivée et en concurrence.
  `test_perf_chromium.py` vérifie la confirmation et la rupture sur écran étroit.
  La reprise après perte prolongée de connexion et l'autorité des contrats restent MVP-06/08.

### 2 · MVP-06 — Revenir après une coupure

- **Anomalies reproduites.** Le retour au premier plan appelait `/api/resume`
  avant le rejeu : achat interrompu avant émission perdu. Un 409 en mer pouvait
  réclamer à nouveau la session ; à quai il imposait un rechargement. La reprise
  HTTP pouvait aussi montrer un stock commun périmé.
- **Correction.** Le retour au premier plan rejoue d'abord le paquet original
  (même identifiant et révision), puis synchronise la position courante. Une
  coupure conserve le paquet en mémoire, avec délai maximal de requête et
  nouvelle tentative au rythme de la boucle existante. Le navigateur avertit le
  joueur. Un 409 suspend les écritures et propose une reprise explicite dans cet
  onglet, sans recharger la page. Une ouverture de page ou reprise explicite
  réattribue la révision et lit les stocks/PNJ actuels dans la transaction SQLite.
  Le reçu du dernier ordre ne vaut que pour sa révision d'origine.
- **Tests.** `test_client.cjs` coupe avant émission et après validation, vérifie
  les soldes, le retour au premier plan, le conflit et la reprise explicite.
  `test_exchange_http.py` vérifie les reçus après redémarrage SQLite/Node,
  le marché actuel, les répétitions à heure égale et deux ordres concurrents
  du même capitaine. `test_offline_restart.py` fixe l'horloge et vérifie le
  rattrapage de la traversée. `test_perf_chromium.py` vérifie les interruptions
  au port et l'actualisation en mer sur bureau et format étroit.
- **Limites.** Le cookie demeure l'identité. Une fermeture complète avant
  validation serveur abandonne l'ordre non confirmé ; aucune tentative nouvelle
  n'est créée automatiquement au redémarrage de la page. Le dernier ordre
  confirmé et sa progression restent en SQLite. Pas de transfert d'appareil,
  ni de modification de l'autorité des contrats (MVP-08).

### 3 · MVP-08 — Accepter et livrer un premier contrat

- **Reproduction avant correction (main `12b6da1`).** Sur une base temporaire à
  horloge fixe, le client soumet un contrat d'une unité de vivres à Port-Libre
  pour 9 999 PO ; le serveur l'accepte, livre dans le port d'origine et paie.
  La réinjection du contrat dans un nouveau snapshot paie une deuxième fois.
  Le rejeu du même identifiant d'ordre renvoyait déjà le reçu sans paiement
  supplémentaire ; les révisions et la reprise de MVP-06/07 sont conservées.
- **Correction.** `server.py:synchronize` ignore toute modification cliente de
  `contracts`, y compris au premier démarrage. Node émet l'offre du port
  d'escale depuis les stocks communs hydratés, puis accepte l'offre de la
  révision précédente (aucun montant, bien, quantité ou destination en argument).
  Acceptation, abandon et livraison sont des ordres à reçu métier. La livraison
  valide le port, la cargaison et l'état, puis débite cinq unités, crédite
  la prime existante et incrémente le stock du port dans la même transaction SQLite
  que la révision, le reçu et la sauvegarde. Un origin livré reste terminé.
- **Continuité.** Sans migration du schéma : les contrats historiques cohérents
  conservent leur origin/destination et les ports terminés ; bien, quantité et
  récompense sont recalculés d'après les règles historiques. Une paire de ports
  invalide ou un origin déjà terminé ne redevient pas actif. L'offre est personnelle
  (pas de réservation de stock). La destination apparaît parmi les repères sans
  transformer une information contractuelle en découverte cartographique.
- **Parcours.** Missions, journal, taverne et carte affichent l'offre ou l'état
  confirmé, la quantité en cale, le manque et la prime. Accès au marché, cap manuel
  vers le repère au premier départ si le capitaine ne maîtrise pas encore le cap
  automatique, livraison/abandon et résultat persistant. Les commandes de contrat
  sont bloquées pendant le reçu et son rejeu ; aucun LAB requis.
- **Réception.** `test_contract_http.py` couvre falsifications, acceptations et
  livraisons répétées, refus sans débit, achat, navigation, soldes et stocks exacts,
  deux capitaines, deux ordres concurrents sur une révision, reprise avant/après
  commit, redémarrage SQLite/Node, contrat historique et abandon. La recette
  Chromium existante inclut le parcours Missions → marché → cap → livraison aux
  deux tailles d'écran (avec et sans diagnostic). `fast` et `m2` (45 scripts)
  réussis localement ; ChromeDriver absent. Le run CI
  [#68](https://github.com/Ryxeuf/archipel/actions/runs/50862880892) sur
  `9ab36fd` confirme les 45 scripts puis les quatre parcours (1280 et 390 px,
  diagnostic désactivé et activé), y compris le marché et la reprise.
  Le commit documentaire demeure soumis à la même CI avant fusion.
- **Limites.** Ne généralise pas l'autorité de l'or aux aventures et actions
  locales hors contrat, ne corrige pas les primes frauduleuses déjà créditées
  dans les anciennes sauvegardes. Une fermeture avant envoi garde la limite MVP-06.
  Pas de mission procédurale, de changement de version ou de schéma.

### 4 · MVP-GEO-01 — Limiter la carte reçue à ce que connaît le capitaine

- **Reproduction sur `c8dd0d4` (22 décembre 2026).** Six lieux hors de `seen` dès
  le premier état, graine et générateur livrés, comptoir de mission avant acceptation,
  quatre PNJ même hors de vue. Une clé de secteur ajoutée au paquet révélait deux
  îles de plus, dont le récif. Un faux indice restait dans l’état synchronisé.
- **Correction.** Port-Libre est public. Une offre de transport nomme le port,
  son acceptation en donne la position. La mission maritime, l’épave, le coffre et
  la patrouille sont résolus dans Node. Le cartographe propose une carte sans
  indiquer sa cible. Une carte achetée accorde un cap, seule la visite vaut relevé.
  Les indices n’ouvrent ni le terrain, ni les stocks, ni le secteur entier.
  Les états, reprises et anciens reçus passent par `knowledge.py`. Le serveur
  conserve son atlas complet et ignore les secteurs et découvertes soumis.
  Aucun changement de schéma, d’identifiants, de graine ou de génération v2.
- **Validation locale.** 47 scripts M2, dont les deux contrôles du générateur.
  `test_knowledge_http.py` couvre deux cookies, la falsification, le marché des
  cartes, les caps, le terrain commun, les PNJ, les anciens reçus et le redémarrage
  en route vers le Récif des Sables 150 (#129). Chromium 159, 390 et 1 280 px avec
  puis sans diagnostic, valide aussi le retour, les menus et le rechargement.
- **Mesure locale.** À quai, base temporaire et horloge fixe, le corps JSON de la
  première réponse passe de 8 479 à 8 226 octets, puis de 7 090 à 6 837 avec
  delta de brouillard. État compact renvoyé au serveur hors enveloppe, 5 973
  puis 1 448 octets. Cadence inchangée. Sur 100 synchronisations après chauffe,
  médiane voisine de 1,6 ms. P95 des intervalles entre images de 16,7 ms aux
  deux tailles. Ces mesures ne qualifient ni un téléphone physique ni la charge.
- **Limite.** La graine et le générateur historiques ont déjà circulé. Conserver
  exactement la v2 ne peut empêcher une reconstruction hors ligne à partir de
  ces anciennes copies. Le client M2 actuel ne distribue plus ces éléments.

### 5 · MVP-PERF-03 — Fluidité multijoueur

- **Mesures du 22/12.** [Protocole, comparaison et commandes](specs/MVP-PERF-03.md).
  Après la [référence #12](specs/MVP-PERF-02.md), deux profils sur un même serveur
  reproduisent les saccades du voisin malgré 60 FPS. Sur deux passages de 64 s,
  le p95 du pas non nul du voisin passe de 30,70–31,26 à 0,44–0,51 unité.
- **Correction.** Lisser uniquement les coordonnées reçues des navires visibles,
  retirer immédiatement les absents et conserver la limite de vue. Recaler les grands
  écarts du joueur sans reculer au rejeu d’un reçu ancien. Même boucle Canvas,
  même protocole et même autorité serveur. Aucun changement de sauvegarde.
- **Réception.** Tests M2 et Chromium, dont deux capitaines simultanés. Une heure
  automatisée à deux sur base temporaire, retour à Port-Libre et découvertes vérifiées.
  P95 image au plus 16,8 ms par fenêtre. Quelques tâches longues isolées subsistent.
  Mobile émulé uniquement. Contrôler gestes, chauffe et réseau réel sur téléphone
  lors de MVP-12.

## MVP-09 — Rencontrer et échanger

Dans le mode joueur, Radio et les navires cyan donnent accès aux capitaines
visibles. Les messages sont locaux et modérables. Après débarquement dans un
des trois ports, un vendeur peut réserver un lot de vivres, bois ou fer, et
un autre capitaine l'acheter. La recette couvre la concurrence à trois, la
perte du reçu et la reconnexion. [Règles, mesures et commandes](specs/MVP-09.md).
La qualification d'une heure de #131 reste acquise pour cette référence.
La durée complète avec échanges répétés reste à confirmer pour #132.

## Reste du MVP et sortie

- **Prochaine priorité proposée, P0 · volet sauvegarde de MVP-11.** Restaurer
  une copie cohérente du monde, y compris le journal SQLite, après une absence.
  Comparer horloge, positions, progression, lots réservés, créances, reçus,
  stocks et ravitaillement PNJ avant de rejouer les derniers ordres. Un
  redémarrage sur le même fichier ne qualifie pas la restauration.
- **P0 · intégrité.** Compléter les preuves de financement et de paiement unique
  des autres gains (missions, cartes, aventures, combat, chantier). Les ordres
  serveur existent déjà pour plusieurs de ces gains. Vérifier leurs conditions
  et leur rejeu avant d'ouvrir l'économie.
- **P1 · continuité de MVP-10.** Mesurer un aller-retour rentable après provisions,
  recrutement et soldes. Vérifier le retour à Port-Libre sans vivres, sans or,
  après retraite ou avarie et après absence. Qualifier les rôles de pêche et
  de navigation avec un nouveau joueur. Ne pas modifier le rythme sans cette preuve.
- **P2.** Relevés #94, solde après paie #96, besoins nets #99, temps écoulé #120
  (même attente #101/#113). Lisibilité tactile, accessibilité et retours de progression.
- **MVP-12, recette proposée.** Deux personnes, bureau et téléphone, une heure sans LAB.
  Chacune choisit un cap, découvre un lieu, réalise un bénéfice et améliore son bateau
  ou son équipage. Se retrouver, échanger, suspendre puis reprendre. Relever les blocages,
  soldes, stocks et pertes éventuelles. Demander à chacune ce qui lui donne envie de repartir.
  Une réussite technique seule ne conclut pas sur le plaisir. Recette non exécutée.

## P3 et idées conservées

Après MVP, reprendre selon les besoins l'économie avancée, l'autonomie PNJ, les institutions,
le PvP, les missions émergentes, les navires personnalisés et le laboratoire complet.
Conserver comme pistes les extensions, biomes et monstres des profondeurs. La variante
de densité #15 reste expérimentale. Voir [index et archives](INDEX.md).

## Retour interface et monde de test du 23 décembre

- Correctif de navigation : dernier cap graphique conservé à l'arrêt, à l'arrivée et après rechargement du même profil lorsque le navigateur a mémorisé le cap.
- Administration : [réinitialisation v2 et choix de graine](specs/M2-WORLD-ADMIN.md), avec copie SQLite préalable et révision invalidée. Ne pas confondre cette copie avec la restauration qualifiée de MVP-11.
- **P1 · géographie v3**, [générateur, réglages et réception](specs/M2-GEOGRAPHY-V3.md). Prévisualisation et activation explicite de la v3 dans la capitainerie, avec sauvegarde préalable. V2 inchangée sur le monde existant. Le contrat aller-retour à deux a été qualifié sur base temporaire ; la recette prolongée MVP-10/12 et la restauration MVP-11 restent à mener.
- Accès joueur direct par cookie, authentification réservée à la capitainerie. Comptes utilisateurs et reprise multi-appareils après le MVP.

