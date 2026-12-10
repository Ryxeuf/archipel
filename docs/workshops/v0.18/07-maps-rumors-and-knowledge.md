# v0.18 — Atelier 07 : Informations, cartes et rumeurs

**Nouvelle présentation détaillée**, rédigée maintenant sur la base de la validation globale ; jamais présentée auparavant sous cette forme. Exemples et laboratoires pédagogiques, non exécutés ; les paramètres nouveaux ne sont pas des arbitrages individuels de Rémy. [Source figée](https://github.com/Ryxeuf/archipel/blob/f225d9ff124535ffd0b92008b6fca1434d0d20f2/docs/design/MAPS_RUMORS_AND_KNOWLEDGE.md) · [Spécification](../../specs/V0.18.md).

## I. Le monde et sa représentation
Une carte appartient à la connaissance d'un personnage, non à une interface omnisciente. Un explorateur peut connaître une côte ancienne, un marchand posséder des prix récents, un marin avoir entendu une rumeur contradictoire. Réutiliser mémoire et perception v0.15, preuves et provenance v0.17. La v0.18 rend ces informations transmissibles, consultables et potentiellement commercialisables.
| Couche | Nature | Vieillissement |
| --- | --- | --- |
| Géographie observée | Terre, mer, relief accessible | Stable sauf changement réel |
| Ressources | Localisation et état connu | Variable selon exploitation |
| Routes | Trajet et conditions observées | Variable |
| Risques | Incidents, météo, observations | Date et contexte essentiels |
| Politique | Frontières, autorisations, services | Version et connaissance |
| Économie | Prix, offres, stocks observés | Rapide, pas prix actuel garanti |
| Personnes/navires | Dernière information | Position et date, pas suivi omniscient |
Une couche peut être inconnue alors qu'une autre est acquise. Copier une carte transmet son contenu, non l'expérience personnelle de navigation. Un nom inconnu reste inconnu même si la position approximative est observée.

## II. Modèle des renseignements
Vérité simulée, observation, souvenir, assertion, document et conclusion institutionnelle restent distincts. Chaque assertion : sujet, propriété/valeur ou zone, date d'observation, date de réception, précision, confiance, provenance et accès. Les références aux racines permettent de distinguer sources indépendantes et répétitions. Une donnée peut être sincèrement erronée ; authentique ne signifie pas vraie. Une correction est un nouvel événement lié, jamais réécriture silencieuse.
Les cartes fusionnent couches et références, sans écrasement arbitraire de contradictions. Conserver résolution et limites de couverture. Un rapport affirmant qu'une ressource existe à J10 n'est pas garanti à J60. La géographie stable ne se dégrade pas artificiellement par simple passage du temps.

## III. Rumeurs et propagation
Une rumeur est une assertion communiquée ; elle peut être résumée, déformée, contestée ou obsolète. Les acteurs choisissent de transmettre selon relations, intérêts, droits, temps et connaissance. Le réseau n'est pas omniscient ; une correction doit parvenir par un canal réel. La révélation d'une rumeur peut déclencher une recherche ou une décision de commerce, pas une mission automatique. La confiance dépend de l'observateur, pas d'un score universel de vérité.
Un membre d'équipage peut partager une carte ou conserver un renseignement privé. Quitter une organisation ne supprime pas ses souvenirs. Révocation de droit d'accès bloque accès futur, non connaissance déjà acquise. Les secrets ne doivent pas apparaître dans les erreurs, exports ou UI de joueur. Archivage/synthèse des informations secondaires protège références aux droits, preuves et causes.

## IV. Laboratoires
### L1 — Fraîcheur et confiance
Prix fer 10 PO observé J0, rumeur 18 reçue J4 (origine J1), observation 14 à J4. Demi-vie prix 4j proposée v0.15 : fraîcheur du premier .5, de la rumeur liée à J1 ~.595, observation récente 1. Varier âge, confiance et précision ; score pédagogique = confiance×fraîcheur×précision, sans supprimer contradictions. Une donnée récente mais peu fiable ne domine pas systématiquement. Afficher date observation et réception séparément.
### L2 — Provenance et corroboration
A observe ; B copie A ; C raconte B ; D observe indépendamment. Quatre transmissions/observations, deux racines. Varier groupes de sources et contradiction ; afficher graphe A->B->C et D. Un résumé citant A et D conserve les deux références ; une copie n'ajoute pas racine indépendante. Aucun verdict numérique automatique.
### L3 — Fusion cartographique
Carte A contient 10 cellules observées, B 8, intersection 4 : union 14, non 18. Varier tailles et chevauchement, afficher zones inconnues, dates et précision par couche. Les 14 cellules sont connues après acquisition autorisée, mais l'XP d'exploration personnelle ne croît pas. Si deux cartes divergent sur ressource, conserver assertions datées.
### L4 — Correction différée
Rumeur reçue par port A à J2, par B à J5 ; correction émise J4, reçue par A J4 et B J8. À J6, A peut connaître correction, B ancien récit ; aucune propagation rétroactive. Varier délais, réception, accès et refus de transmettre ; afficher état réel et croyances séparées.

## V. Interfaces et laboratoire
Carnet : filtres par couche, lieu, source, date, confiance, contradiction et droits. Carte : hachures ou indication d'incertitude, aucun marqueur secret révélé ; juxtaposer observations et estimations. Journal : corrections et rétractations reliées. Inspecteur LAB : graphe sources, versions, dates, projection connue vs réalité, croissance des références, causes de décisions. Tester copie, correction tardive, départ d'équipage, archive et tentative de fuite.

## VI. Arbitrages proposés sous validation globale
- Connaissances individuelles et couches datées, aucune découverte implicite par contrat ou copie.
- Provenance commune, indépendance des sources et contradictions conservées.
- Fraîcheur contextualisée, géographie stable sans péremption automatique, informations dynamiques datées.
- Rumeurs et corrections transmises réellement ; partage explicite et confidentialité, souvenirs non effacés magiquement.
- Archivage conservatif et narration facultative sans faits inventés ; cartographie scientifique avancée reportée.

## VII. Recette
| Cas | Résultat attendu |
| --- | --- |
| Carte copiée | Contenu acquis, pas XP gratuite |
| Île inconnue | Aucun affichage de vérité |
| Deux récits même source | Non corroboration |
| Source indépendante contradictoire | Deux assertions conservées |
| Prix ancien | Date visible, pas prix actuel garanti |
| Correction en transit | Croyance ancienne possible |
| Départ équipage | Souvenir conservé |
| Révocation accès | Accès futur bloqué, historique traité |
| Archive d'une preuve active | Référence conservée |
| Rejeu | Même propagation à mêmes entrées |


## Référentiel consolidé reproduit intégralement

# Informations, cartes et rumeurs — v0.18

Validation globale atelier 7 ; approfondissements proposés.
G1. Réutiliser connaissance v0.15 et provenance v0.17 : vérité, observation, souvenir, assertion, document et conclusion distincts. Donnée structurée avec sujet, valeur ou zone, date observation/réception, source racine, précision, confiance, droits d'accès. Inconnu distinct de faux. Aucune mise à jour omnisciente.
G2. Carte individuelle en couches : géographie stable observée, toponymes, ressources, dangers, routes, frontières, prix et services dynamiques. Chaque couche porte provenance et fraîcheur ; zones non vues inconnues ; carte copiée transmet seulement son contenu, non découverte personnelle ni expérience gratuite. Fusion de cartes par références, garder contradictions et résolution spatiale, pas d'écrasement automatique.
G3. Rumeur = assertion communiquée, éventuellement incomplète, erronée, déformée ou ancienne ; propagation selon contacts, accès, intérêts et délais. Même origine répétée ne devient pas confirmation indépendante. Correction/rétractation conserve historique et suit les canaux ordinaires.
G4. Obsolescence différenciée : géographie stable non périmée par défaut, prix/positions/dangers datés ; vieillissement réduit utilité ou confiance contextuelle, ne transforme pas automatiquement fait ancien en mensonge. Estimations distinguées des mesures ; hypothèses concurrentes consultables.
G5. Carnet personnel filtré par connaissances et droits, partage collectif explicite ; connaissance mémorisée distincte de possession d'un document. Départ d'équipage ne supprime pas souvenirs ; révocation d'accès n'efface pas connaissance déjà acquise. Secrets et provenance privée protégés dans les projections.
G6. Information peut créer besoin, objectif et offre via décision ; pas de mission ni prix garanti. Rétention bornée par archivage/synthèse conservant sources et références juridiques, contractuelles et historiques ; aucun LLM n'invente faits. Cartographie scientifique avancée reportée.

Statut : conception non implémentée. Détails nouveaux délégués, à éprouver en recette ; aucun chiffre de laboratoire n'est une mesure. Voir [référentiel](EMERGENT_MISSIONS.md), [spécification](../specs/V0.18.md).


## Limites
Aucun test de moteur exécuté. Laboratoires à reproduire, non interfaces intégrées au jeu. Les règles validées des versions précédentes et la spécification priment.
