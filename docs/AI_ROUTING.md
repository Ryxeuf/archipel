# Routage natif des modèles Codex

Audit du 21 décembre 2026 — Codex CLI `0.172.0-alpha.2`, session
authentifiée via ChatGPT (`codex login status`). Priorité : le jeu, pas
l'orchestration. Aucun fournisseur, compte API, service ou dépendance ajouté.

## Politique effective (partiellement automatique)

Dans un dépôt local approuvé, `.codex/config.toml` propose Sol / medium
pour le principal. C'est un défaut de projet, pas un verrou : les options
CLI explicites ont priorité. Si un autre compte/client ne propose pas Sol,
sélectionner un modèle disponible dans son sélecteur ou via `-m` avant
de démarrer ; aucune bascule silencieuse n'est garantie. Le fichier ne modifie
pas la configuration personnelle. Les instructions d'AGENTS.md donnent les
critères dès la session ; elles ne changent pas le modèle principal par elles-mêmes.

| Chantier | Profil | Identifiant | Effort |
|---|---|---|---|
| Audit initial, rationalisation, architecture serveur | Architecte | `gpt-6.3-astra` | high |
| Optimisation complexe, synchronisation multijoueur | Architecte | `gpt-6.3-astra` | high |
| Concurrence, transactions critiques, persistance, sauvegardes, sécurité | Architecte | `gpt-6.3-astra` | high |
| Génération procédurale | Développeur | `gpt-6.2-sol` | high |
| Métier, frontend/backend, ergonomie, bugs courants, tests d'intégration complexes | Développeur | `gpt-6.2-sol` | medium |
| Tests unitaires simples, CI triviale | Exécutant | `gpt-6-luna` | medium |
| Documentation courante, modifications mécaniques | Exécutant | `gpt-6-luna` | low |

La cible correspond au catalogue de cette session : les trois identifiants
sont affichables et supportent les efforts de la matrice. L'accès effectif à
chaque modèle pour chaque compte, client ou future session n'est pas garanti.
On ne lance pas un autre modèle uniquement pour déterminer la classe d'une tâche.

Trois agents de projet sous `.codex/agents/` sont définis selon le format
natif : `architecte` (high), `developpeur` (medium), `executant` (medium).
Ce sont des rôles de **sous-agent**, pas des profils de lancement CLI.
Medium pour l'Exécutant délégué permet de vérifier ses corrections ; pour un
travail de documentation ou mécanique en session principale, choisir low.
Sol/high pour la génération se sélectionne sur le principal ; le rôle
`developpeur` fixe medium et ne prétend pas s'adapter automatiquement.

Ne déléguer qu'un travail autonome et suffisamment substantiel pour compenser
le contexte dupliqué. Le principal garde le plan, l'intégration et la livraison.
Un contrat MVP complet doit rester dans un seul fil ; ne pas créer un agent
par test ou fichier. Après un premier échec, corriger à partir des preuves ;
après deux tentatives infructueuses sur le même problème, réévaluer et passer
directement au niveau adéquat (sans parcourir tous les niveaux). Si le principal
ne peut pas changer, proposer une reprise avec le diagnostic, ou confier
une investigation ciblée à l'Architecte si la délégation est disponible.
Pas de retry sans borne ni de seconde analyse complète.

## Audit des mécanismes

| Capacité | Statut et conséquence |
|---|---|
| Sélection modèle / effort | Documentée et vérifiée : `codex --help`, `codex debug models`, catalogue des agents de cette session. Pas d'appel d'inférence de qualification. |
| Authentification par abonnement | Vérifiée par `codex login status` (ChatGPT). Aucun changement du fournisseur ou de l'authentification ; les agents héritent du parent. |
| Défaut par dépôt, persistance | Documenté pour CLI et IDE, dépôt de confiance seulement ; syntaxe et schéma officiels validés, démarrage strict isolé réussi. Les choix CLI explicites prévalent sur le dépôt, lui-même prioritaire sur les profils personnels. |
| Profils CLI nommés | Documentés et confirmation de `--profile` dans l'aide locale. Depuis 0.134, ce sont des fichiers `$CODEX_HOME/nom.config.toml` personnels. Pas de table historique `[profiles.*]` ni de copie automatique dans le HOME. Activation de tels profils non testée. |
| Agents spécialisés, délégation, modèle et effort distincts | Documentation native locale : trois champs requis `name`, `description`, `developer_instructions`, plus `model` et `model_reasoning_effort`. Fichiers vérifiés syntaxiquement et contre les champs documentés ; le catalogue de délégation de cette session contient les trois modèles. Chargement effectif des rôles du dépôt et exécution déléguée non testés. Les valeurs d'un rôle prévalent sur les valeurs de spawn. |
| Changement de modèle en cours de session | Le sélecteur interactif `/model` CLI et le sélecteur IDE/app sont documentés. Non testés ici. Une session hébergée peut avoir une interface différente. |
| Routage automatique du principal, fallback et escalade | Pas de réglage stable documenté et vérifié permettant la matrice métier automatique ou l'escalade après échecs. La décision reste une instruction ; changement explicite du principal si nécessaire. |
| Expérimental | `codex features list` expose notamment `step_model_switching` (en développement, désactivé). Le catalogue mentionne Ultra sur certains modèles ; la documentation décrit sa délégation proactive, pas cette politique de routage. Ne rien activer pour ce chantier. |
| IDE et Cloud | Le partage des couches CLI/IDE est documenté. La prise en compte de ces fichiers et agents en Cloud n'a pas été vérifiée ; préférer le sélecteur de la surface utilisée. |
| API séparée | Les workflows API et leurs mécanismes d'agents ont leur propre tarification. Exclus du chantier ; aucune clé ni mécanisme de substitution. |

Contrôles locaux : parsing TOML des quatre fichiers, validation JSON Schema
officielle de `config.toml`, contrôle des champs des rôles et des efforts
du catalogue, `git diff --cached --check` dans un dépôt temporaire contenant
les fichiers. `codex app-server --strict-config --print-startup-config`
réussit avec un CODEX_HOME temporaire et un projet de test approuvé par option
CLI. Avec le HOME fourni par l'environnement, le strict mode échoue sur une
ancienne option globale `features.experimental_use_rmcp_client` hors
périmètre ; aucune modification de ce HOME. La lecture native de contexte via
`debug prompt-input` n'a pas pu aboutir (bwrap/NETLINK_ROUTE interdit).
Ne pas assimiler ces tests à une exécution réelle des agents ou à une
qualification du client utilisateur. Le checkout Git direct n'est pas
disponible dans cette session ; la publication passe par le connecteur GitHub
et les validations M2/e2e existantes de la PR, pas par de nouveaux tests.

## Utilisation

Dans un checkout approuvé (CLI compatible et compte ChatGPT connecté) :

```sh
codex
codex -m gpt-6.2-sol -c 'model_reasoning_effort="high"'
codex -m gpt-6.3-astra -c 'model_reasoning_effort="high"'
codex -m gpt-6-luna -c 'model_reasoning_effort="low"'
codex -m gpt-6-luna -c 'model_reasoning_effort="medium"'
```

Dans un fil interactif, sélectionner `/model` quand disponible. Les profils
personnels `--profile` restent facultatifs ; attention, les valeurs de projet
ont priorité, donc utiliser les options explicites ci-dessus pour une
dérogation de session. Dans IDE/Cloud, sélectionner le modèle et l'effort
offerts avant le chantier, sans supposer la prise en charge des rôles locaux.

Exemple : un contrat de transport MVP ordinaire commence avec Sol/medium et
effectue ses tests en direct. Une anomalie reproductible de double paiement
révèle de la concurrence : utiliser Astra/high pour l'investigation ciblée
ou reprendre avec ce modèle et le résultat des tests. Pour une correction
isolée d'une faute dans la documentation, ouvrir Luna/low directement.
Pas de délégation pour une simple faute.

Pour modifier la politique, mettre à jour les champs des TOML, la matrice et
AGENTS.md après vérification des modèles du compte. Pour désactiver : retirer
`.codex/config.toml` et les trois fichiers d'agents et supprimer la section
correspondante d'AGENTS.md (et cette référence dans DECISIONS.md) ; les
préférences personnelles restent inchangées. Pour une session seulement,
choisir explicitement le modèle/effort voulu ; ne pas désactiver les contrôles
de sécurité du dépôt. Si un modèle devient indisponible, sélectionner son
équivalent accessible et adapter les TOML par PR.

## Économie attendue

La grille ChatGPT/Codex de la vitesse Standard indique un coût en crédits
par token plus bas pour Luna que Sol, et pour Sol qu'Astra ; elle distingue
aussi les limites d'usage incluses (estimations variables selon plan et modèle).
Il ne s'agit pas de convertir les tarifs API en quota Plus ni d'une garantie
d'économie chiffrée. Les gains plausibles viennent surtout des tâches simples
traitées directement par Luna, de la limitation du contexte et des niveaux
de raisonnement, et de la suppression des délégations redondantes. Sol et Astra
ont des plages d'usage incluses qui se chevauchent ; seule l'utilisation réelle
dans le tableau de bord permet de confirmer les gains.

## Sources officielles (consultées le 21 décembre 2026)

- [Configuration de base et précédence](https://learn.chatgpt.com/docs/config-file/config-basic)
- [Configuration avancée et profils](https://learn.chatgpt.com/docs/config-file/config-advanced#profiles)
- [Référence](https://learn.chatgpt.com/docs/config-file/config-reference) et [schéma JSON](https://learn.chatgpt.com/docs/config-schema.json)
- [Sous-agents et rôles personnalisés](https://learn.chatgpt.com/docs/agent-configuration/subagents)
- [Modèles](https://learn.chatgpt.com/docs/models) et [usage / crédits](https://learn.chatgpt.com/docs/pricing)
- [Sélection des modèles](https://developers.openai.com/api/docs/guides/model-selection)

Manuel officiel récupéré dans cette session via l'assistant documentaire
OpenAI, complété par les commandes locales précitées.
