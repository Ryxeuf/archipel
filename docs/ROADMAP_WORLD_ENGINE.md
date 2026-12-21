# Archipel — Feuille de route du monde persistant

> Proposition de simulation antérieure au présent audit. Voir [M2 actuel](PROJECT_STATE.md) et [priorités](MVP_ROADMAP.md).

**14 décembre 2026 · Proposition technique · Suivi des travaux de simulation**

[Feuille de route générale](ROADMAP.md) · [Périmètre et critères du MVP multijoueur](specs/MULTIPLAYER_MVP.md) · [Prototype M1](../multiplayer/README.md)

## Premier résultat attendu

Un marchand achète des vivres à Boisvert, effectue la traversée et les revend à Port-Libre alors que tous les joueurs sont déconnectés. Au retour, un capitaine constate le nouveau stock et peut acheter les vivres livrés. Le journal du serveur permet de retrouver le lot, les deux transactions et le trajet.

La preuve de continuité doit être observable **avant la première reconnexion**. Le serveur doit aussi pouvoir redémarrer pendant la traversée sans perdre le navire ni verser deux fois le produit de la vente.

## Point de départ et périmètre

La [roadmap générale](ROADMAP.md) décrit les essais M1 jusqu’à la v0.13.6-m1, dont les achats concurrents et la revente avec marge par lot. Le [prototype multijoueur](../multiplayer/README.md) fournit les scénarios de référence. Le [déploiement Docker](../compose.yaml) consulté le 14 décembre déclare le service web seul. La première tâche consiste à vérifier les fonctionnalités effectivement présentes dans le backend déployable.

Les numéros SIM désignent des travaux techniques. Les jalons M1 à M4 gardent le sens défini dans le MVP. La recette de ce chantier contribue à A0–A5 sans valider à elle seule l’ouverture de l’alpha.

| Étape du projet | Travaux | Résultat observable |
| --- | --- | --- |
| Transition M1 → M2 | SIM-01 à SIM-04 | Une traversée engagée se termine sans navigateur ouvert et résiste à une interruption |
| M2 | SIM-05 à SIM-07 | Le marchand autonome agit sur le même marché que les joueurs |
| M3 | SIM-08 | La pré-alpha dispose de mesures de charge et d’une procédure de restauration éprouvée |
| M4 | Suivi de SIM-08 | Ouverture progressive selon les résultats de la recette globale |
| Extensions | SIM-09 et SIM-10 | Décisions plus riches et changement d’échelle selon les besoins mesurés |

## Architecture proposée

Conserver le code métier dans le backend Symfony. Construire une image Docker commune et lancer deux processus indépendants. Le service web accepte les intentions des joueurs. Le moteur permanent ordonne les actions et applique les transitions du monde.

| Composant | Rôle et limites |
| --- | --- |
| PHP 8.5, Symfony 8.2, FrankenPHP | Servir le jeu, authentifier les sessions, recevoir les commandes et filtrer les lectures selon le capitaine |
| Symfony Console, service Docker `world-engine` | Exécuter `php bin/console archipel:world:run` en continu, avec arrêt propre et redémarrage supervisé |
| PostgreSQL et Doctrine | Conserver l’état de référence, les ordres, les échéances et le journal. Prévoir DBAL pour les lots et mesurer avant d’optimiser |
| Client web | Afficher les données autorisées et interpoler les déplacements. Recharger un état cohérent après une coupure |
| Mercure / SSE, optionnel | Diffuser les changements validés si le rafraîchissement HTTP devient insuffisant |
| Symfony Messenger, optionnel | Traiter les tâches secondaires rejouables, par exemple les rapports du laboratoire |

### Règles d’exécution

1. **Réception.** Le serveur vérifie l’identité, attribue une séquence et enregistre la commande avec une clé unique par monde et acteur. Distinguer une demande reçue d’une action effectivement exécutée. Une répétition identique retrouve son résultat. Refuser toute réutilisation de la clé avec un contenu différent.
2. **Horloge.** Persister le temps simulé, son ancrage UTC, la vitesse, le statut, la graine et l’état du générateur aléatoire. Les dates envoyées par le navigateur ne font jamais avancer le monde.
3. **Ordre.** Un seul moteur détient le verrou PostgreSQL du monde sur sa connexion dédiée. En cas de perte du verrou ou de la connexion, interrompre les écritures. Traiter les échéances et commandes par date simulée puis séquence persistée. Revalider fonds, distance, capacité et stock au moment de l’exécution.
4. **Transaction.** Valider ensemble les effets métier, le résultat, les prochaines échéances et le curseur de reprise. Si le lot est incomplet, conserver la position exacte dans la chronologie. Publier les changements après validation. Un client ayant manqué une notification peut relire l’état.
5. **Visibilité.** Garder la géographie commune, la cartographie personnelle et les informations perceptibles séparées. Les journaux détaillés du laboratoire restent réservés aux administrateurs autorisés.

### Rythme et reprise

Commencer avec un réveil du moteur toutes les 250 ms, la navigation à la seconde et une réévaluation des décisions ordinaires toutes les 10 à 60 secondes simulées. Ces valeurs sont des hypothèses de laboratoire. Mesurer le retard, le coût et la réactivité avant de les retenir.

Une activité longue programme sa fin. Un événement pertinent peut l’interrompre et invalider son échéance. Par exemple, un marchand qui change de cap ne doit jamais déclencher l’arrivée prévue sur son ancien trajet.

| Situation | Comportement proposé |
| --- | --- |
| Dernier joueur déconnecté | Poursuivre la simulation normale. Maintenir les ordres autorisés, les escales protégées et les restrictions hors ligne du MVP |
| Déploiement planifié | Cesser de prendre de nouveaux lots, terminer ou annuler la transaction courante, reprendre au dernier curseur validé |
| Panne | Rejouer les échéances en retard par lots bornés. Afficher le retard et différer les actions dépendantes d’un état périmé |
| Interruption prolongée | Prévoir un seuil configurable de reprise supervisée, à fixer après mesure. Journaliser toute décision de suspendre ou de rattraper le temps |
| Pause volontaire du laboratoire | Geler le temps simulé et réinitialiser son ancrage à la reprise pour éviter un rattrapage involontaire |

## Travaux et critères de réception

Cocher chaque tâche après avoir lié son commit, son scénario reproductible et le résultat constaté. Les dépendances indiquent l’ordre de réalisation proposé.

### Fondations — M1 vers M2

- [ ] **SIM-01 — Établir la référence M1.** Inventorier les chemins de lecture et d’écriture du prototype et de Symfony. Rejouer à deux clients le changement de cap, l’achat du dernier lot, la revente et la reconnexion. Documenter les écarts et conserver une partie de test exportable.
- [ ] **SIM-02 — Persister le monde.** Après SIM-01, ajouter PostgreSQL, le pilote PHP, les migrations et un volume durable. Transférer le scénario de référence en conservant les identités, positions, cartes, lots, soldes et stocks. Vérifier qu’un achat concurrent ne produit qu’un gagnant et qu’une réponse perdue ne provoque aucun second débit.
- [ ] **SIM-03 — Faire avancer le monde.** Après SIM-02, livrer le service permanent, l’horloge injectable et le verrou par monde. Déclencher un voyage, fermer les clients et observer l’arrivée depuis le journal. Lancer un second moteur et vérifier qu’il ne traite aucune action du même monde.
- [ ] **SIM-04 — Garantir la reprise.** Après SIM-03, ajouter les échéances annulables, le curseur et le rattrapage. Interrompre le moteur avant puis après validation d’une arrivée. Comparer les résultats à une exécution sans interruption. Vérifier aussi qu’un changement de cap annule l’ancienne arrivée.

### Vie autonome — M2

- [ ] **SIM-05 — Créer le laboratoire minimal.** Après SIM-04, isoler les données et les droits du laboratoire. Permettre pause, avance contrôlée, réinitialisation et export des traces. Avec les mêmes entrées, la même graine et les mêmes règles, comparer les états métier obtenus en temps normal et accéléré. Vérifier que le monde de production reste inchangé.
- [ ] **SIM-06 — Mettre un marchand en circulation.** Après SIM-05, utiliser un automate simple pour acheter, charger, naviguer, vendre et attendre. Faire passer joueurs et PNJ par les mêmes contrôles métier. Si un joueur prend le dernier lot, le marchand doit différer son achat ou changer de plan sans générer de cargaison.
- [ ] **SIM-07 — Fermer la boucle économique.** Après SIM-06, documenter une source de vivres, une consommation locale et les règles de prix. Tracer les entrées et sorties. Ajouter un ordre simple d’équipage autorisé hors connexion et un compte rendu au retour. Vérifier la reprise après pénurie et l’existence d’une activité accessible au joueur sans argent.

### Exploitation — M3 et M4

- [ ] **SIM-08 — Qualifier et exploiter le service.** Après SIM-07, mesurer le retard de simulation, le temps de traitement p50/p95/p99, la mémoire, le CPU, les requêtes SQL, les ordres en attente et les PNJ bloqués. Tester une restauration sur une base vide et un déploiement avec trajet en cours. Distinguer la santé du serveur web de la progression effective du moteur. Publier les résultats et les seuils d’alerte retenus avant élargissement.

### Extensions conditionnelles

- [ ] **SIM-09 — Enrichir les décisions.** Après SIM-06 et retour des joueurs, introduire progressivement Utility AI pour les priorités, GOAP pour les plans complexes et des machines à états pour l’exécution. Ajouter connaissances datées, personnalité, emploi et délégation. Expliquer une décision à partir des informations accessibles au PNJ.
- [ ] **SIM-10 — Ajuster le niveau de détail.** Si les mesures de SIM-08 le justifient, comparer simulation individuelle, événements distants et population agrégée. Vérifier la conservation des personnes, biens, fonds et engagements lors des transitions. L’arrivée d’un joueur ne doit pas créer de richesse ou révéler une zone inconnue.

## Recette prioritaire — Une nuit sans joueur

Utiliser une copie isolée de Boisvert et Port-Libre. Pour le premier test, figer les prix et désactiver les autres échanges, la production, la consommation et les frais. Les valeurs suivantes servent uniquement au test.

| État | Départ | Après achat | Après vente |
| --- | ---: | ---: | ---: |
| Vivres à Boisvert | 20 | 15 | 15 |
| Vivres en cale | 0 | 5 | 0 |
| Vivres à Port-Libre | 2 | 2 | 7 |
| Trésorerie de Boisvert | 0 | 10 | 10 |
| Trésorerie du marchand | 30 | 20 | 35 |
| Trésorerie de Port-Libre | 50 | 50 | 35 |

1. Programmer un seul aller simple avec achat à 2 et revente à 3 par unité. Fermer tous les clients avant le premier achat.
2. Observer la chronologie côté serveur sans ouvrir le jeu. Vérifier que les 22 unités et les 80 pièces sont conservées à chaque étape.
3. Rejouer avec un arrêt brutal en mer, puis avec un arrêt juste après la vente. Attendre la fin du rattrapage. Exiger une seule vente et une marge de 5.
4. Rouvrir deux sessions. Vérifier le stock partagé de 7 unités, la confidentialité des cartes et la possibilité d’acheter réellement une unité. Le stock commun doit alors passer à 6.

### Campagnes suivantes

| Campagne | Protocole | Preuve à conserver |
| --- | --- | --- |
| Économie | Réactiver production et consommation. Simuler 1 puis 30 jours sur plusieurs graines | Bilan par ressource et monnaie, pénuries, durée des blocages et causes |
| Endurance | Faire tourner 7 jours réels sans joueur, avec 3 ports, 10 navires marchands, 50 PNJ et quelques établissements | Activité par jour, transactions, trajectoires, variations de prix, mémoire et retard. Distinguer cette campagne d’un essai accéléré |
| Pré-alpha | Tester 5 à 10 clients simultanés puis 10 à 30 selon les mesures, sur ordinateur et mobile | Matériel, version, latences, erreurs, coût du moteur et effet sur l’expérience de jeu |

Pour chaque campagne, conserver le commit, les paramètres, la graine, les données initiales, les commandes, les journaux et les écarts. Toute création ou destruction de richesse doit avoir une cause explicite. Les tailles des campagnes sont des objectifs d’essai, sans garantie de capacité.

## Arbitrages et traçabilité

**Origine.** Synthèse de l’échange du 14 décembre 2026 sur la continuité du monde sans joueur, rapprochée du MVP du 10 décembre et de l’essai M1 du 13 décembre. La proposition initiale M1–M10 est réorganisée ici sous les identifiants SIM pour préserver les jalons existants.

**Choix proposés.** Réutiliser Symfony et Docker pour limiter le coût de maintenance. Réserver cron aux opérations périodiques comme le déploiement. Écarter le calcul déclenché uniquement à la reconnexion, qui empêcherait de constater une livraison en l’absence de requête. Reporter Redis, le découpage en services Go ou Rust et la simulation détaillée de toute la population jusqu’à identification d’un coût mesuré. Aucun LLM requis pour le fonctionnement courant.

**Suivi.** Reporter les validations séparément dans `docs/workshops/`, les règles métier dans `docs/design/` et les spécifications, tickets et preuves de recette dans `docs/specs/`, conformément à [AGENTS.md](../AGENTS.md). Ce document décrit une proposition. Il ne modifie ni le code ni la version du jeu et ne rapporte aucun résultat de performance.
