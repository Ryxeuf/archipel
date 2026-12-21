# Reprendre Archipel

Audit du 21 décembre 2026 sur main `09bc8a1` (PR #122). Aucune observation de production.
**Cible** — M2 multijoueur, client 0.13.2 dans `sailing.js`, statut M2.2.4c dans `play.html`.
Les derniers correctifs n'ont pas changé ces libellés. Ne pas déduire une version des ateliers.
**Prochain changement conseillé** — [MVP-07, achat sur stock périmé](MVP_ROADMAP.md).
[Code](ARCHITECTURE.md) · [Commandes](DEVELOPMENT.md) · [Index par thème](INDEX.md)

## Ce qui fonctionne sur une base temporaire

- Deux profils obtiennent des capitaines distincts. Accès joueur direct, administration protégée.
- Un profil retrouve son bateau via le cookie. La reprise change la révision.
- Carte, cap manuel, mouvement, échantillons de position, arrêt et brouillard incrémental.
- Répéter le dernier ordre renvoie le reçu. Un ordre concurrent sur une ancienne révision reçoit 409.
- Après réouverture SQLite et Node, le trajet avance à +1 s et finit au rattrapage à +12 s
  dans le scénario de test. Une seconde reprise au même instant conserve l'arrivée.
- Génération v2 reproductible dans les deux sens et avec répétition sur trois graines de test.
  Sur 256 secteurs de premiers-vents, 192 vides et 154 lieux. Une seule graine en jeu.
- Achat de carte personnel, exploration, récolte partagée, vente unique du relevé,
  témoignage, fabrication/recyclage et amélioration de vigie testés dans `test_atlas.py`.
- Offre entre joueurs de cinq vivres, deux acheteurs successifs pour le même lot,
  répétition de l'achat, crédit unique du vendeur et reprise testés par cette PR.
- Diagnostic facultatif, mesures bornées du rendu et du réseau, progression en pourcentage.
- Preuves et commandes reproductibles dans [Développement](DEVELOPMENT.md).

## Présent dans le code, couverture partielle

- Prévision locale du déplacement, carte globale et centrée. Le serveur fixe le trajet.
- Présence de proximité, radio commune et échanges dans les trois ports fondateurs.
  Les trois profils du test d'échange n'établissent ni la tenue en charge ni la modération.
- Quatre marchands et stocks communs de vivres, bois et fer. Production et consommation
  périodiques. Les comptoirs régionaux suivent aussi des règles propres à la partie.
- Recrutement, affectations, formation, salaires et entretien. Vérifier la durée réelle
  d'une première sortie, les coûts en mer et la reprise à quai sur téléphone.
- Contrats et missions livrables par ordre. Acceptation de contrat encore côté navigateur.
- Combat, aventure et chantier conservent des transitions locales. L'or et les récompenses
  ne sont pas entièrement sous autorité serveur. L'alpha publique reste à qualifier.
- Horloge et trajets sans client, rattrapage au retour. Aucune preuve de restauration
  après panne en écriture ou de stabilité sur une heure avec plusieurs personnes.
- Administration de consultation. Aucun laboratoire complet démontré sur M2.

## Risques à reproduire en priorité

1. Sur une copie neuve à Port-Libre, A et B voient 30 bois. A achète cinq bois pour 55 PO.
   B achète encore à 55 PO avec sa vue ancienne. Un profil actualisé à 25 paie 60 PO.
   Le prix dépend de la copie du capitaine. Le stock global est ajusté après l'ordre.
   Avec cinq vivres en stock, le deuxième achat déclenche un conflit, sans stock négatif.
   Le client à quai traite ce conflit comme une reprise de session et recharge la page.
2. Le dernier reçu protège une répétition immédiate. La reprise remplace le reçu et la
   révision. Tester la perte de réponse suivie d'un retour d'arrière-plan et d'un autre onglet.
3. Six lieux hors de `seen` dans le premier état de la fixture. Masquage visuel et envoi
   des secteurs coexistent. Les règles de génération sont aussi distribuées au navigateur.
4. La référence Chromium du 16 décembre est locale, autour de 60 FPS. Elle ne reproduit
   pas les ralentissements signalés à distance. Mesurer avant de changer le rendu.
5. Cookie perdu ou appareil différent, nouveau capitaine. Aucun transfert M1 ou solo vers M2.

## Contributions et travaux ouverts

Au 21 décembre, 38 PR fusionnées intitulées « DevPilot: … », recoupées avec les diffs
et les tests. La navigation locale M2.2.4c et le moteur partagé précèdent ces PR.

- Contrôles de coordonnées et d'identifiants, atlas, ordres d'équipage, étape manuelle,
  refus du commerce en combat, accès joueur sans invitation et administration conservée.
- Collecte et instrumentation PERF-01A/B/C. Le panneau, la recette navigateur et la
  référence mesurée ont été intégrés séparément. La redirection racine vient de la PR de préparation DA07 (#58).
- Aide sans JavaScript, libellés accessibles, distance, vivres, cale, prévisions,
  relevés des marchés, marges, arrivages et progression du trajet (#121).
- 11 issues ouvertes, aucune PR ouverte avant cette branche. Les cas #100 et #112
  sont couverts par #121 et DA09-009. #11 regroupe des mesures déjà présentes.
- Les quatre réceptions rouges sur cette base correspondent à #94, #96, #99
  et #120 (même attente que #101 et #113). Elles restent exécutables indépendamment.
- #13 attend une mesure probante. #1 et les campagnes d'agents sont en sommeil.
  Aucun ticket modifié, service arrêté ou réglage externe changé par cette mission.

## Trois priorités

1. Faire payer le juste prix et gérer le dernier lot sans interrompre la partie.
2. Reprendre une traversée ou un achat interrompu sans perte ni double application.
3. Sécuriser le premier contrat de bout en bout, avec un résultat compréhensible.

La [roadmap active](MVP_ROADMAP.md) précise les cinq PR et la recette d'une heure.
L'[ancien état](PROJECT_STATUS.md) conserve les validations et leur chronologie.
