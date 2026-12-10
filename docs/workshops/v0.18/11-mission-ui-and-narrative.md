# v0.18 — Atelier 11 : Interfaces, journal, notifications et narration

**Nouvelle présentation détaillée**, rédigée maintenant sur la base de la validation globale ; jamais présentée auparavant sous cette forme. Exemples et laboratoires pédagogiques, non exécutés ; les paramètres nouveaux ne sont pas des arbitrages individuels de Rémy. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/MISSION_UI_AND_NARRATIVE.md) · [Spécification](../../specs/V0.18.md).

## I. Une interface d'opportunités, pas un catalogue omniscient
Le joueur doit pouvoir découvrir une offre dans un port, recevoir un message, conserver une ancienne proposition, prendre une initiative et suivre plusieurs engagements. L'interface ne doit jamais inventer une disponibilité ni révéler un objectif secret. Réutiliser carnet des marchés, Table des cartes, journal des missions et projections de connaissance.
| Vue | Contenu accessible |
| --- | --- |
| Bureau des commissions | Offres connues, date/source, destination si connue, financement, conditions |
| Mes contrats | Versions acceptées, obligations, échéances, contributions et preuves |
| Mes demandes | Besoins/objectifs, fonds, candidatures, réception et paiements |
| Carnet | Carte connue, observations, rumeurs, contradictions et documents |
| Courrier | Messages reçus/envoyés, dernier statut connu, accusés |
| Journal | Événements vécus ou communiqués, activités et chronologie |
| Notifications | Événements importants, configurables et regroupés |

La disponibilité réelle est vérifiée à acceptation. Une offre inconnue ne s'affiche pas ; une offre ancienne peut rester dans carnet sans garantie. Distinguer « échéance connue dépassée », « état actuel non confirmé » et « offre retirée selon message reçu ». Les erreurs doivent expliquer l'action impossible sans divulguer auteur, position, fonds ou autre secret.

## II. Maquettes fonctionnelles
### Bureau des commissions
Exemple fictif, J31 :
| Offre connue | Échéance connue | Financement annoncé | Dernière info |
| --- | --- | --- | --- |
| Approvisionnement de Boisvert | J42 | 420 PO réservés | J31 |
| Cartographie d'un passage | J45 | 180 PO | J29 |
| Recherche d'un marin | J40 | 250 PO | J28 |
Filtres : catégorie, destination, admissibilité connue, financement, délai, état de fraîcheur. Pas de tri par danger réel caché. Fiche : objectif, méthode libre/contraintes, type effort/résultat, version, conditions, preuve, conditions de paiement/annulation, coût prévisionnel non garanti. Une acceptation est une commande réelle, non un changement local du bouton.
### Fiche de contrat
Exemple 40 bois, deux tranches : 20 livrés, 20 reconnus, droit 210, payé 100, reste dû 110 ; seconde tranche active. Présenter quantité physique, progression reconnue et règlement séparément. Historique : acceptation J31, chargement J32, remise J34, attribution J35, paiement J36. Accès aux preuves et recours selon droits.
### Création d'une mission
Commanditaire habilité sélectionne besoin/initiative, objectif structuré, quantité/délai, effort ou résultat, audience, critères, rémunération, garantie, parts, annulation et preuve. Aperçu fonds libres, montant engagé et conditions ; confirmation atomique. Aucune cible inexistante créée par formulaire. Candidatures examinées selon critères annoncés, contre-proposition versionnée.
### Carnet et carte
Couches connues, date et provenance, limites spatiales et précision, information reçue vs constat direct. Routes et navigation restent selon compétences, aucune découverte implicite par mission. Documents et licences distincts de souvenirs. Courrier affiche seulement statut effectivement connu.

## III. Journal et alertes
Journal unifié par références d'événements, pas deuxième historique divergent. Filtres : navigation, économie, contrats, courrier, exploration, santé et institutions. Distinction constat, estimation, témoignage, conclusion. Clôture archive au lieu de supprimer. Notifications prioritaires : échéance proche connue, besoin de validation, danger observé, fonds insuffisants, indisponibilité, message important, résultat et dette. Regrouper répétitions ; ne pas interrompre le joueur avec chaque tick. Priorités configurables, aucun événement privé d'un tiers.
Narration déterministe par gabarits : « À J34, A a remis 20 unités de bois à B » seulement si événement accessible. LLM facultatif ultérieur peut reformuler les mêmes faits autorisés, jamais inventer événement, preuve, récompense, connaissance ou décision. Le moteur fonctionne sans modèle ni réseau. Localisation textuelle préparée ; les noms et titres sont données, pas logique métier.

## IV. Laboratoires
### L1 — Projection réelle/connue
Trois offres : O1 réellement active et connue ; O2 retirée J32 mais dernier message J31 ; O3 active et inconnue. À J33, joueur voit O1, O2 avec date et incertitude, pas O3. Tentative O2 : refus générique « offre indisponible » selon droits, pas cause secrète. Varier réception des corrections, dates et accès ; comparer projection à laboratoire.
### L2 — Budget de création
Fonds 600, réserve 200, libre 400 ; projet garanti 420 -> confirmation refusée ou reconfiguration. Varier quantité, rémunération et garantie ; aperçu doit être revalidé au commit de commande, pas garantie de fonds. Simuler autre engagement entre aperçu et confirmation.
### L3 — Progression et notifications
100 PO payés sur 210 acquis ; progression physique 20/40, reconnaissance 20/40, paiement 100/210. Varier quantités, preuve et versements ; trois indicateurs différents. Dix événements de progression mineurs regroupés, une échéance critique séparée. Aucun gain affiché avant confirmation moteur.
### L4 — Narration filtrée
Événement réel : livraison et litige confidentiel. Acteur autorisé à livraison seulement : gabarit mentionne transfert accessible, jamais litige. Varier accès, sources et type de narration ; tester UI, export, erreurs et texte produit. LLM absent : mêmes faits et parcours fonctionnels.

## V. Accessibilité et laboratoire
Mobile, clavier, focus, lisibilité, modalités non bloquantes, hors ligne, anciens parcours et fallback graphique. Mesurer temps d'ouverture, taille projection et performance sur appareil réel ou émulation explicitée. Inspecteur LAB : comparaison projections, provenance, accès, notifications, événements et commandes ; aucune mutation par lecture. Test de fuite sur rendu, export normal, erreurs et narration.

## VI. Arbitrages proposés sous validation globale
- Journal unifié et offres connues datées, aucune interface omnisciente.
- Fiche contrat séparant progrès, reconnaissance, dette et paiement ; création joueur habilitée et atomique.
- Cartes/courrier selon connaissances et compétences, notifications configurables regroupées.
- Gabarits déterministes, LLM éventuel de présentation seulement ; anciens parcours, mobile, clavier et offline conservés.
- Projection et tests de fuite dans chaque lot ; pas de mise en scène narrative créant des faits.

## VII. Recette
| Cas | Résultat |
| --- | --- |
| Offre inconnue | Absente |
| Offre retirée non reçue | Ancien renseignement daté |
| Acceptation obsolète | Refus revalidé |
| Budget change après aperçu | Confirmation revalidée |
| Contrat partiel | Trois indicateurs distincts |
| Journal clôturé | Historique conservé |
| Destination secrète | Non révélée |
| Notification répétée | Regroupement configurable |
| LLM absent | Parcours fonctionnel |
| Mobile/offline | Utilisable sans réseau |


## Référentiel consolidé reproduit intégralement

# Interfaces, journal et narration — v0.18

Validation globale atelier 11 ; approfondissements proposés.
K1. Bureau des commissions local et carnet personnel : offres effectivement reçues, dates et sources, filtres par activité, destination, admissibilité connue, financement, échéance et incertitude. Afficher offre périmée connue comme telle seulement après information ou échéance connue ; revalidation à acceptation.
K2. Fiche contrat : parties, version, objectifs, conditions, financement, réservations, responsabilités, échéances, contributions, progrès réel, preuves, état d'attribution, solde et recours. Expliquer prérequis manquants sans révéler secrets ; action disponible selon droits.
K3. Création de mission par joueur habilité : sélectionner besoin ou objectif, résultat/effort, quantité, échéance, audience, critères, rémunération, modalités d'annulation ; aperçu budget et engagements, confirmation atomique. Pas de formulaire créant une cible inexistante.
K4. Journal unifié : événements vécus ou communiqués, activités et contrats, découvertes, messages, alertes et historique ; distinguer constat, estimation, témoignage et conclusion ; ne pas effacer l'histoire en clôture. Notifications importantes configurables et regroupées, aucune interruption modale systématique.
K5. Carte/carnet : couches connues datées, origine et précision, objectifs spatiaux uniquement si information acquise ; itinéraire selon compétences existantes, aucune découverte implicite par mission. Mobile, clavier, lisibilité, fonctionnement hors ligne, anciens parcours et rendu conservés.
K6. Texte déterministe par gabarits à partir des données autorisées, traduction/localisation préparées ; LLM facultatif ultérieur pour présentation, jamais décision métier, fait, preuve, récompense ou accès supplémentaire. Événement narratif écrit compatible avec mêmes opérations. Tests de fuite via UI, erreurs, notifications et exports.

Statut : conception non implémentée. Détails nouveaux délégués, à éprouver en recette ; aucun chiffre de laboratoire n'est une mesure. Voir [référentiel](EMERGENT_MISSIONS.md), [spécification](../specs/V0.18.md).


## Limites
Aucun test de moteur exécuté. Laboratoires à reproduire, non interfaces intégrées au jeu. Les règles validées des versions précédentes et la spécification priment.
