# Direction artistique

Archipel associe des scènes isométriques en pixel art à une interface de carte maritime sombre. Le client M2 affiche par défaut le décor tropical et les sprites du [lot P0](specs/M2-INTERFACE-P0.md). Les sprites et tuiles historiques restent disponibles en secours. Les panneaux suivent le bleu profond de l’interface et le laiton des commandes de navigation.

Sur la carte, le navire garde sa voile dorée et le cap est pointillé. Les ports du pacte ont un pictogramme ocre, les comptoirs connus un pictogramme vert d’eau, et les missions portent un losange bleu clair. La forme du losange et son libellé complètent la couleur. Les noms utilisent un cartouche contrasté. Lorsque l’espace manque, le placement des libellés privilégie la mission, Port-Libre et les ports.

Les symboles sont dessinés par le canevas ou intégrés en caractères dans l’interface. Aucun téléchargement d’asset n’est nécessaire pour jouer. Les [captures du prototype](screenshots/) montrent le résultat sur ordinateur et sur mobile simulé.


Les navires régionaux utilisent la silhouette de bateau existante avec une voile vert d’eau, assortie aux comptoirs. Le carnet des marchés conserve la palette des autres fenêtres et distingue les chiffres observés de leur date de relevé.

## Direction cible — Art Pack Pilot 01

Direction validée pour les nouveaux visuels : pixel art isométrique détaillé, coloré, légèrement stylisé, ambiance maritime tropicale. Bois chaud, laiton, voiles de toile, bleu profond, turquoise et végétation verte ; silhouettes lisibles et accents de couleurs servant à identifier les objets. Préserver la distinction existante des marqueurs de carte et la lisibilité des labels.

Les planches générées servent de sources brutes et de références visuelles. Les personnages et navires suivront une structure modulaire, avec l’identité, les vêtements et les outils indépendants des compétences, et le pont et les équipements indépendants de la coque. Les contrôles portent sur la projection 2:1, l’éclairage, l’échelle, la profondeur et les pivots. Voir [le pipeline d’intégration et son inventaire](ASSET_INTEGRATION.md).


Le témoin G1 emploie le palmier, le rocher, le buisson à baies et le coffre fermé du Pilot 01. Les quatre points de contact au sol se placent sur le pivot (32, 53). Le palmier a été réduit pour dégager davantage le coffre sur l’île des Brumes. La [planche comparative](screenshots/pilot01-comparaison.png) montre les silhouettes à la même échelle sur deux fonds. Les captures en jeu figurent dans le [rapport G0/G1](TEST_GRAPHICS_G0.md).
