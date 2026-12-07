# Architecture du prototype

`index.html` reste l’unité de distribution. Il contient les sprites incorporés, le moteur historique et les nouvelles sections injectées à partir de `src/`. `tools/embed.py` met ces sections à jour sans dépendance de construction externe.

| Composant | Responsabilité |
| --- | --- |
| `src/ship-hour.js` | Rations, solde, travail et vitesse. Les mêmes fonctions opèrent sur la partie et sur une copie de prévision. |
| `src/missions.js` | Catalogue, destination procédurale, état et historique, livraison et règlement. |
| `src/voyages.js` | Liste d’étapes, transitions d’itinéraire et simulation d’un trajet. |
| `src/maritime-ui.js` | Journal maritime, consultation de destination et tableau de préparation. |
| `src/maritime.html` et `src/maritime.css` | Fenêtres, libellés, états visuels et adaptation mobile. |
| `src/economy.js` | Profils de marché, liaisons régionales et règlement des cargaisons |
| `src/economy-ui.js`, `src/economy.html`, `src/economy.css` | Marché local et relevés datés du carnet |
| Moteur historique du HTML | Carte et brume, navigation continue, ports et commerce, exploration terrestre, pont, ressources visuelles, sauvegardes. |

Les missions et les étapes référencent les identifiants du générateur de secteurs. La mission calcule un aperçu à partir de la graine et matérialise le secteur à l’acceptation. Les données de visibilité sont écrites par l’exploration normale. Le cap reconnaît le propriétaire de la navigation planifiée afin qu’un changement manuel n’avance pas l’itinéraire.

Le stockage local v4 migre les clés v3, v2 puis v1. La partie contient les secteurs, inventaires, découvertes, personnages, missions et étapes. Les sauvegardes d’une version antérieure restent dans leur clé. Après une livraison, les modifications de l’inventaire, du marché, de la récompense et de l’état terminal sont enregistrées ensemble dans le même instantané JSON.

Pour une extraction ultérieure, repérer en priorité le générateur et les stocks, l’état versionné, les horloges de simulation et le rendu des scènes. Les sources v0.8 utilisent encore les données et le cycle d’affichage de la page. Une séparation complète du moteur et une persistance serveur relèvent des phases suivantes.


Le réseau régional utilise les aperçus du générateur existant pour choisir ses ports. Une liaison a un identifiant dérivé de ses deux extrémités. Les navires régionaux, leurs cargaisons, les registres de livraison et les relevés du capitaine sont enregistrés dans `W.economy`. Le pilote du joueur et la brume continuent à dépendre de l’état de navigation et des découvertes.
