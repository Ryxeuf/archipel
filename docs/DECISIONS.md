# Décisions structurantes

Synthèse du 21 décembre 2026. Les sources détaillées et leurs validations restent dans Git.
Une décision de conception ne démontre ni sa réalisation ni son déploiement.

| Portée et statut | Choix et raison | Référence |
|---|---|---|
| Interface M2 (23 décembre 2026) | Conserver le Canvas et les projections du jeu. Adapter les commandes au format de l’écran et superposer les détails pour stabiliser la carte. Charger les visuels facultatifs depuis M2. | [Interface P0](specs/M2-INTERFACE-P0.md) |
| Direction confirmée | Livrer une boucle multijoueur agréable avant les systèmes avancés. L'heure de jeu à plusieurs est l'objectif de recette actuel. | [Cadrage](specs/MULTIPLAYER_MVP.md), [priorités](MVP_ROADMAP.md) |
| Monde retenu | Archipel initial reconnaissable, déterminisme et carte individuelle pour partager le terrain sans partager automatiquement les découvertes. Protéger les sauvegardes v2. | [Monde maritime](design/MARITIME_WORLD.md), [audit](specs/MVP-GEO-SIM-AUDIT.md) |
| Navigation en service dans le code | Conserver la carte et la réponse visuelle locale pour la fluidité. Le serveur décide positions, arrivée et exploration. | [M2.2.4c](../archipel-m2/INSTALLATION.md) |
| Accès M2, #57 et #58 | Entrer directement sur /play avec un profil par cookie pour faciliter l'essai. Garder l'administration séparée et protégée. Ceci remplace l'invitation joueur de M2. | [DA07](specs/DA07.md) |
| Déploiement actuel du dépôt | Symfony sert la page. Python, SQLite et Node font vivre le monde et réutilisent les règles. Préserver le stockage et séparer le solo. | [Architecture](ARCHITECTURE.md) |
| Validation et publication | Branche, PR et contrôles obligatoires. Version du jeu inchangée pour cet audit. Les campagnes DevPilot sont suspendues dans les priorités, les acquis et tests sont conservés. | [Consignes](../AGENTS.md), demande du 21 décembre |
| Routage Codex natif (21 décembre 2026) | Sol/medium par défaut ; sélection explicite du modèle principal, agents de projet seulement pour délégation utile ; aucun orchestrateur ni API additionnelle. | [Audit et politique](AI_ROUTING.md) |
| Cartographie M2 (22 décembre 2026) | Conserver la géographie v2 en SQLite. Générer et résoudre les indices côté serveur. Projeter les réponses par capitaine, y compris au rejeu. La graine historique déjà diffusée reste une limite. | [MVP-GEO-01](MVP_ROADMAP.md) |
| Rencontres M2 (22 décembre 2026) | Vigie individuelle pour les positions, portée réciproque pour la radio. Garder les lots publics de chaque quai avec réservation des biens et de la place, pour conclure malgré une coupure sans créer de marché mondial. | [MVP-09](specs/MVP-09.md) |
| Traçabilité | Conserver ateliers et arbitrages, y compris les choix rejetés. Une synthèse courte oriente la reprise sans remplacer les preuves. | [Ateliers](workshops/README.md) |

## Restent des propositions

Les réglages chiffrés des [cinq ateliers](workshops/mvp-multiplayer/README.md), la densité
expérimentale de #15, l'ordre détaillé des extensions et la capacité d'accueil ne sont pas
des engagements de production. Les règles de confirmation de prix de la roadmap sont
une recommandation à éprouver, sans modification métier dans cette PR.
