# Autorité et continuité de M2 — 16 décembre 2026

Audit mainteneur des demandes #14, #15 et #16, base 368e7f7. Les essais
utilisent les règles du dépôt et des sauvegardes temporaires. Aucun accès
au monde déployé. Aucun changement de version ou de format.

## Géographie et visibilité

sailing.js calcule coastalBlock sur des régions de 4 × 4 secteurs et en
sélectionne un bloc côtier de 2 × 2. La division entière par plancher inclut
les coordonnées négatives. generate réserve 0,0 à l'archipel initial et
utilise une graine par secteur. appendOutpost dispose de son propre tirage.
navigation.cjs réemploie ces règles dans le simulateur Node. server.py
synchronize impose premiers-vents et geography 2, reprend les cartes
stockées, reconstruit les découvertes et applique les stocks communs.
Le client utilise les mêmes règles et chartPoints filtre selon seen avec
des marqueurs supplémentaires pour contrats, missions et aventures.

Le test test_geography_order.cjs a comparé 256 secteurs de -8 à 7 sur
chaque axe, en ordre direct, inverse et répété. Identifiants uniques,
p0 conservé, contenus égaux par graine. Sur premiers-vents, 192 secteurs
vides et 154 lieux. Sur audit-alpha, 191 et 146. Sur audit-beta, 191 et
151. Les deux graines expérimentales ne sont pas acceptées par le serveur.
test_atlas.py a réussi avec deux capitaines, contrôle du bois, de la
récolte commune, des cartes et de la vente répétée. test_positions.py
a réussi sur HTTP local pour mouvement, brouillard, répétition et arrêt.

Point ouvert pour #14. La première réponse de synchronize contient six
lieux absents de seen dans ce scénario. Le filtrage visuel ne suffit donc
pas à garantir le secret cartographique. fogDelta limite les cellules
transférées et conserve les chunks. Décider des informations publiques
des missions et des ports avant de définir une projection serveur par
capitaine et de dissocier les règles de génération du client.

## Proposition pour #15

Conserver le générateur v2 pour les sauvegardes actuelles. Tester hors ligne
une v3 explicitement versionnée, tirage régional par graine et coordonnées,
puis tirage indépendant pour chaque île et port. Réserver 0,0 et les identifiants
historiques. Tester 15 % de secteurs habités comme variante face au bloc
actuel, jamais comme contrainte de production. Vérifier distances et routes
aux frontières, stocks, ports, destinations de contrats, cartes achetées
et positions des navires. Ne migrer que sur copie avec comparaison des
identifiants, restauration et accord sur la visibilité. Aucun nouveau biome.

## Continuité #16

Lecture statique du backend Symfony. ArchipelPlayController transmet /play
au service m2:8080. Aucun moteur de simulation trouvé dans backend/src.
compose.override.yaml monte m2-world sur /data. Dans le prototype Python,
WorldServer.service_actions déclenche environ chaque seconde une transaction
SQLite avec ocean.tick et passage.run_due. L'horloge repose sur le temps
mural et la ligne ocean. Le rattrapage de l'océan est borné à 900 intervalles
par passage. Les trajets dans passages deviennent éligibles après 0,5 s.
Le simulateur Node avance par pas de 60 s au plus. Une reconnexion peut
enchaîner les pas. Le port et le combat ont des conditions distinctes.

test_offline_restart.py a lancé un trajet puis fermé SQLite et le processus
Node. Après réouverture, sans client, le navire a avancé à +1 s. À +12 s
le rattrapage de reconnexion a terminé le trajet et supprimé son échéance.
La répétition au même instant conserve l'état. Horloge contrôlée et appels
directs aux fonctions serveur. Redémarrage système, panne en transaction,
horloge reculant et charge multijoueur prolongée restent à tester.

## Expérience hors ligne #15 du 16 décembre 2026

Le script test_geography_candidate.cjs réutilise le générateur réel et
filtre les groupes côtiers de 2 × 2 par région de 4 × 4 avec un second tirage
déterministe. La probabilité théorique de conserver un groupe est 60 %,
soit une cible expérimentale de 15 % de secteurs côtiers hors exception
initiale. Sur les coordonnées -32 à 31 incluses, premiers-vents conserve
577 secteurs sur 4096, audit-alpha 553 et audit-beta 577. Cet échantillon
ne garantit aucune densité hors de la zone mesurée.

L’ordre inverse produit les mêmes résultats. Les contenus des secteurs
retenus, y compris les identifiants, stocks et le départ, sont identiques
à la v2. La simulation de chargement JSON sur une copie de carte partielle
préserve le stock modifié et génère les secteurs manquants selon la v2.
Les anciennes parties gardent donc leur générateur. Aucune conversion
en place, aucune activation serveur. Supprimer des groupes rendrait
certaines destinations historiques inaccessibles. La validation des
distances et des contrats reste nécessaire avant tout usage en jeu.
