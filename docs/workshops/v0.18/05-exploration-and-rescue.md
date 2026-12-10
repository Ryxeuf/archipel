# v0.18 — Atelier 05 : Exploration, recherche et sauvetage

**Nouvelle présentation détaillée**, rédigée maintenant sur la base de la validation globale ; jamais présentée auparavant sous cette forme. Exemples et laboratoires pédagogiques, non exécutés ; les paramètres nouveaux ne sont pas des arbitrages individuels de Rémy. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/EXPLORATION_AND_RESCUE.md) · [Spécification](../../specs/V0.18.md).

## I. Une exploration dont le résultat n'est pas écrit
Une compagnie souhaite étudier une île. Un équipage manque à l'appel. Un navigateur découvre une épave sans commanditaire. Ces situations partagent le même moteur de déplacement, de perception, de connaissances et de contrats, mais ne demandent pas le même résultat. Le monde doit pouvoir répondre « rien trouvé » sans inventer une cible.
| Activité | Objectif possible | Réussite selon clause |
| --- | --- | --- |
| Cartographie | Observer une zone | Rapport de couverture et précision |
| Prospection | Rechercher une ressource | Effort documenté ou découverte vérifiée |
| Recherche | Localiser une personne ou un bien | Information vérifiée ou rapport négatif admissible |
| Sauvetage | Prendre en charge une personne | Assistance et remise réelle |
| Récupération | Récupérer un bien identifiable | Garde, remise et droits examinés |
L'exploration libre reste accessible sans contrat ; la génération déterministe de la géographie et des ressources ne dépend pas de l'acceptation. Une zone inconnue peut rester inconnue après une expédition mal préparée. Les coordonnées transmises sont des renseignements datés, pas la vérité omnisciente.

## II. Effort et résultat
Un commanditaire doit expliciter question, zone connue ou hypothèse, durée, qualité requise, conditions de preuve, rémunération et limites. Une obligation d'effort rémunère les tâches effectivement admissibles, même si le résultat recherché n'existe pas. Une obligation de résultat peut rester sans paiement si le résultat n'est pas obtenu, sous réserve des frais/étapes convenus. Une combinaison est possible. Le prestataire ne gagne pas de récompense en déclarant simplement avoir inspecté une zone.
Le rapport conserve dates, positions effectivement observées, sources, précision, limites de couverture, contradictions, événements et absence de résultat. « Non observé » ne signifie pas « absent ». Le commanditaire évalue sur informations accessibles ; une erreur peut être contestée. Plusieurs explorateurs peuvent étudier des zones complémentaires, mais une même observation copiée ne devient pas une découverte indépendante.

## III. Recherche et secours
Disparu = information manquante, pas décès confirmé. Réutiliser positions, déplacements, communication, fatigue, santé, soins, capacités de transport, consentement et garde. Assistance spontanée ou financée, indépendamment de faction, selon droits et moyens. La priorité de secours est une politique explicite, non une création gratuite de vivres ou de places. Une personne reste un personnage, jamais un bien appropriable ; une remise à un port ou à une personne habilitée est un trajet réel. La mortalité définitive reste hors périmètre. Une récupération de biens suit les droits et revendications v0.16–17 ; un contrat ne transforme pas automatiquement le récupérateur en propriétaire.

## IV. Laboratoires
### L1 — Couverture et résultat négatif
Diviser une zone fictive en 20 cellules, dont 12 effectivement observées, 8 inconnues. Couverture=60 % (cellules observées distinctes / cellules ciblées). Un rapport requis de 50 % est admissible sur couverture, sous réserve de précision et conditions ; exigence 80 % non atteinte. Varier nombre de cellules 1–100, observées, précision, visibilité, temps et type de contrat. Une observation répétée de la même cellule n'augmente pas la couverture ; aucune cible inventée pour remplir le rapport. Comparer paiement d'effort et paiement de résultat.
### L2 — Recherche incertaine
Dernier renseignement connu : position approximative à J10 ; départ J12 ; trois zones candidates A/B/C et durées estimées 4/6/8h. Budget temporel 10h : A+B envisageable si trajet et moyens compatibles ; C seule possible ; l'utilité dépend des connaissances et conditions. Varier délais, confiance, disponibilité et couverture ; afficher hypothèses, zones inspectées et inconnues, pas position secrète en mode joueur. Ce laboratoire est un modèle abstrait de jeu, non un protocole réel.
### L3 — Assistance et capacité
Navire avec 2 places d'accueil disponibles, 3 personnages nécessitant transport ; un soignant et 2 fournitures. Une prise en charge simultanée de trois excède capacité : coordonner un autre acteur, effectuer des trajets admissibles ou attendre selon conditions. Varier places, moyens, état de santé et durée, suivre personnes à chaque étape, fournitures consommées selon recette reçue. Aucune personne ne disparaît faute de place. Aucun barème médical nouveau.
### L4 — Valorisation libre
Explorateur revient avec rapport, aucun acheteur connu : revenu 0. Si un commanditaire offre 100 PO pour le contenu et possède les fonds, échange possible après vérification ; vente d'une copie ne donne pas une seconde découverte personnelle. Varier intérêt, fraîcheur, provenance et budget ; pas de prix universel.

## V. Interfaces et laboratoire
Journal d'exploration : objectif, carte connue, dernière information reçue, couverture, observations, limites, rapport et état contractuel. Assistance : places disponibles, personnes effectivement prises en charge, besoins et destination accessible. Inspecteur LAB : vérité vs connaissance, zone couverte, sources, événements, capacité et garde, temps et coûts, vérification et litiges. Tester météo, absence de cible, faux renseignement, navire indisponible, reprise lors d'une remise. Aucun accès à la position cachée depuis le joueur.

## VI. Arbitrages proposés sous validation globale
- Exploration libre et commanditée, aucun contenu généré pour garantir réussite.
- Objectif d'effort/résultat explicite ; résultats négatifs et incertains admis selon clause.
- Rapports structurés par couverture, précision, source et limites ; absence d'observation distincte d'absence.
- Sauvetage et récupération réutilisent soins, transport, garde et droits ; disparu non mort automatiquement.
- Valorisation sans acheteur garanti, missions écrites compatibles, recherche multi-flottes et science avancées reportées.

## VII. Recette
| Cas | Résultat |
| --- | --- |
| Acceptation d'une prospection | Aucun gisement ajouté |
| Zone partiellement étudiée | Inconnu préservé |
| Rapport négatif d'effort | Attribution possible selon clause |
| Rapport négatif de résultat | Pas de paiement automatique hors clauses |
| Deux copies même source | Une racine |
| Disparu non localisé | Pas de décès inventé |
| Capacité de secours insuffisante | Pas de transfert fictif |
| Remise réelle | Garde/localisation uniques |
| Bien contesté récupéré | Droits tiers préservés |
| Aventure ancienne migrée | Pas de seconde récompense |


## Référentiel consolidé reproduit intégralement

# Exploration, recherche et sauvetage — v0.18

Validation globale atelier 5 : approfondissements proposés.
E1. Exploration libre ou commanditée ; zone, question, effort ou résultat demandé et qualité de restitution définis. Géographie déterministe, découverte individuelle ; accepter une mission ne matérialise pas une nouvelle île, épave, victime ou trésor.
E2. Recherche fondée sur derniers renseignements datés, incertitude et moyens réels, plans révisables ; personnage disparu distinct de décès, aucune mortalité définitive introduite. Recherche peut échouer ou aboutir à résultat négatif documenté ; contrat d'effort distinct du contrat de résultat.
E3. Observation par capacités et position ; rapport distingue couvert/non couvert, découvert/non observé, précision, origine et date ; absence d'observation ≠ inexistence. Validation sur preuves accessibles, aucune consultation de vérité interne.
E4. Assistance/sauvetage utilise rencontres, soins, garde, déplacements et capacité v0.16 ; consentement et autorisations selon contexte, priorité vitale selon politique explicite, personnes jamais propriété ; transfert au lieu réel, aucun sauvetage instantané.
E5. Récupération de biens réutilise garde, droits tiers, revendications, reconnaissance et restitution ; récompense sur résultat vérifié, pas d'épave renouvelée artificiellement. Incapacité, coût, météo et échec persistent ; secours sans commanditaire possible.
E6. Découverte peut être valorisée après initiative, sans acheteur garanti ; missions écrites compatibles, anciens acquis et aventures migrés sans double récompense. Recherche détaillée multi-flottes et science avancée reportées.

Statut : conception non implémentée. Les détails nouveaux sont des choix de conception délégués, à vérifier lors de la recette ; aucun chiffre de laboratoire n'est une mesure. Voir [référentiel](EMERGENT_MISSIONS.md), [spécification](../specs/V0.18.md). Invariants communs, déterminisme, persistance, joueur/PNJ et laboratoire applicables.


## Limites
Aucun test de moteur exécuté. Laboratoires à reproduire, non interfaces intégrées au jeu. Les règles validées des versions précédentes et la spécification priment.
