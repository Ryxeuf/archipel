# v0.18 — Atelier 08 : Courrier et réseaux de communication

**Nouvelle présentation détaillée**, rédigée maintenant sur la base de la validation globale ; jamais présentée auparavant sous cette forme. Exemples et laboratoires pédagogiques, non exécutés ; les paramètres nouveaux ne sont pas des arbitrages individuels de Rémy. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/MAIL_AND_COMMUNICATION_NETWORKS.md) · [Spécification](../../specs/V0.18.md).

## I. L'information voyage avec les moyens du monde
Un commanditaire à Boisvert écrit à un capitaine à Rochefer. Le message n'arrive pas instantanément parce que les deux acteurs existent dans la simulation. Une liaison dépend d'un messager, d'un navire, d'un relais portuaire ou d'une rencontre réelle. La v0.17 proposait messages structurés et délais ; v0.18 introduit un réseau physique simple, sans télégraphe ni réseau parallèle.
| Concept | Rôle |
| --- | --- |
| Message | Contenu/version, auteur, destinataire, accès |
| Envoi | Tentative de transmettre un message |
| Support | Document physique éventuellement transporté |
| Gardien | Acteur/installation/navire détenant le support |
| Relais | Service réel de dépôt/remise |
| Réception | Livraison effective au destinataire autorisé |
| Lecture | Acquisition ou examen du contenu |
| Accusé | Nouveau message confirmant selon conditions |
Une réception ne signifie pas que le destinataire a lu, accepté ou exécuté. Un contrat ne se conclut pas par simple départ du courrier.

## II. Réseau et itinéraire
Communication locale en présence et disponibilité ; distante via graphe de liaisons dérivées des routes, services, accords et navires existants. Un service peut publier une liaison ou un créneau, sans créer de transporteur au départ. Le planificateur utilise seulement routes et services connus, coût, capacité, délais et risques. Un relais possède une file, des responsables, une capacité et des moyens de stockage. Priorités selon engagements/urgence et disponibilité, non avantage gratuit au joueur.
Message versionné, auteur/destinataire, contenu et confidentialité, date, canal, priorité ; état brouillon -> expédié -> en garde -> transit -> dépôt -> reçu, ou échec/retour. Envoi physique utilise document, enveloppe ou unité de chargement déclarée, garde unique. Remise à un relais ou destinataire autorisé par opération réelle. Destinataire absent : dépôt autorisé, attente ou retour selon clause. Une copie est un exemplaire distinct, jamais duplication d'un original unique.

## III. Délais, échecs et relances
Une route interrompue retarde ou bloque les messages ; avarie, refus, perte ou interception suivent les règles communes. L'émetteur connaît seulement le dernier statut reçu. L'accusé voyage comme tout message. Relancer crée une tentative nouvelle avec même identifiant logique/version, pas un deuxième ordre métier ; réception et traitement idempotents par destinataire/version. Garder trace de toutes les tentatives et des dépôts. Une correction ou révocation est un nouveau message lié ; la validité juridique réelle ne dépend pas automatiquement de la lecture, conformément aux règles v0.17.
Migration : les messages institutionnels en transit restent en transit, sans second envoi ni réception inventée ; si support physique historique absent, conserver statut legacy explicite et règle de transition documentée.

## IV. Laboratoires
### L1 — Comparaison de liaisons
A->B direct 12h, coût 30 PO ; A->C 4h, attente relais 3h, C->B 6h, coût 12+10=22 PO : délai 13h. Varier durée, attente, coût, capacité et disponibilité. Aucun choix universel : urgence peut privilégier direct, coût relais. Si C->B indisponible, état « bloqué/attente », pas délai calculé comme si navire existait. Afficher trajet connu, estimation et contraintes.
### L2 — File et capacité
Relais capacité de prise en charge 5 envois par départ, 8 envois admissibles en file : 5 départ, 3 restent selon priorité déclarée et ordre stable. Varier capacité, priorité, attente et disponibilité navire ; afficher garde et file. Si navire annulé, aucun envoi ne part ; pas de copie créée pour vider la file.
### L3 — Relance et réception unique
Message M v1, tentative T1 retardée, T2 remise J5 ; T1 arrive J7. Réceptions physiques deux, traitement métier une fois pour destinataire M/v1 ; accusé associé à réception réelle, retour éventuellement J9. À J6 l'émetteur peut ignorer la réception. Varier retards, perte, copies et destinataires ; afficher état réel vs connu. Correction M v2 peut être traitée comme version distincte si autorisée.
### L4 — Coûts et confidentialité
Service facture 10 PO, transport réel coûte 7, dépôt 2 : marge 1 si encaissé. Varier prix, coût, gratuité financée et garantie. Document confidentiel visible uniquement par destinataire autorisé, gardien connaît métadonnées nécessaires selon droits ; ne pas supposer accès au contenu parce qu'il transporte. Les détails de cryptographie avancée restent hors périmètre.

## V. Interfaces et laboratoire
Boîte de courrier personnelle : expéditeur/destinataire, contenu accessible, date d'envoi/réception, dernier statut connu, relance, accusés, erreurs. Bureau relais : files, capacité, créneaux, tarifs et mandats. Carte : réseau connu, estimations, aucune position de messager inconnue. Inspecteur LAB : graphe réel/connu, envois et supports, garde, étapes, latence, files, doubles tentatives, traitements, coûts, pertes. Expériences sur fork : rupture de liaison, disparition de service, destinataire absent, relance, sauvegarde pendant remise.
  
## VI. Arbitrages proposés sous validation globale
- Messages persistants versionnés et tentatives distinctes ; réception, lecture et action séparées.
- Réseau physique simple et relais existants, aucune instantanéité distante universelle.
- Garde, capacités, temps, coûts et preuve de remise communs ; échec et dépôt/retour réels.
- Statut connu différent du réel, accusé différé, relance idempotente et correction liée.
- Confidentialité selon droits, migration sans double livraison ; télégraphe, cryptographie et réseaux spécialisés reportés.

## VII. Recette
| Cas | Résultat attendu |
| --- | --- |
| Aucun transporteur | Message en attente |
| Relais saturé | File réelle |
| Dépôt autorisé | Garde unique |
| Destinataire absent | Pas de réception fictive |
| Deux tentatives même version | Traitement métier unique |
| Correction nouvelle version | Historique conservé |
| Accusé retardé | Émetteur non omniscient |
| Mandat révoqué avant réception | Règle réelle et connaissance distinctes |
| Reprise en transit | Aucun envoi dupliqué |
| Lettre confidentielle | Projection filtrée |


## Référentiel consolidé reproduit intégralement

# Courrier et communications — v0.18

Validation globale atelier 8 ; approfondissements proposés.
H1. Message immuable par version, auteur, destinataire individuel/organisation, contenu autorisé, références documentaires, confidentialité, priorité, date, canal, état. Brouillon, expédié, en garde, en transit, déposé, reçu, échec/retour ; réception ≠ lecture ≠ action. Correction est message nouveau lié.
H2. Communication locale en présence selon moyens et disponibilité ; distante via messager, navire, relais portuaire ou service existant. Graphe de liaisons dérivé des activités et accords, non canal instantané universel. Planifier selon routes connues, délais, capacité et coûts ; aucune création de transporteur au départ.
H3. Envoi physique utilise enveloppe/document ou unité de chargement déclarée, garde unique, capacité et déplacement réel. Remise à relais ou destinataire autorisé par opération persistante ; preuve de remise, destinataire absent -> dépôt autorisé, attente ou retour selon clause. Copie explicitement créée distincte de l'original, jamais duplication d'un objet unique.
H4. Retards, indisponibilité, avarie, perte, interception ou refus selon règles communes ; statut réel distinct du dernier statut connu par émetteur. Accusé de réception lui-même transmis, pas de suivi omniscient. Relance explicite avec identifiant logique commun ; destinataire déduplique traitement sans supprimer les traces des tentatives.
H5. Coût réel de transport, rémunération, capacité des bureaux, stocks et budget ; courrier gratuit seulement si pris en charge ou échange direct. Priorité par engagement/urgence/capacité, pas d'omnicanal. Révocation de mandat ou offre peut arriver après expiration, aucune validité rétroactive inventée.
H6. Réutiliser messages institutionnels v0.17, migrer en transit sans doubler leur livraison ; réseau simple avec relais et trajet planifié, pas d'infrastructure télégraphique, cryptographie ou réseau clandestin avancé. Simuler loin du joueur, conserver délais/causalité ; inspecter files, gardes, latences et échecs.

Statut : conception non implémentée. Détails nouveaux délégués, à éprouver en recette ; aucun chiffre de laboratoire n'est une mesure. Voir [référentiel](EMERGENT_MISSIONS.md), [spécification](../specs/V0.18.md).


## Limites
Aucun test de moteur exécuté. Laboratoires à reproduire, non interfaces intégrées au jeu. Les règles validées des versions précédentes et la spécification priment.
