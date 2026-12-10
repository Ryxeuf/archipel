# Temporalité, cadence et absences — v0.20

Conception déléguée, non livrée.

Horloge logique commune, unité et précision documentées, ordonnanceur stable par temps/phase/ID. Séparer temps mural, temps logique, rendu et fréquence des décisions. Conserver phases validées et tester les frontières d'échéance ; éviter les effets rétroactifs. Cadence historique 96 s/j pour régression ; 4 h/j expérimentale, comparer également 1 h/j et 24 h/j comme hypothèses, sans imposer cadence finale. Une modification de cadence change uniquement conversion du temps, jamais vitesses logiques, coûts ou durées métier. HTML fermé ne tourne pas ; avance explicite, bornée, annulable à frontière sûre ; reprise avec snapshot, aucun rattrapage caché. Ordres persistants, délégation, budget, prudence, retour sûr, hivernage si disponible ; absence ne donne ni invulnérabilité ni profit gratuit. Définir distinction absence courte, prolongée et indisponibilité ; protections anti-blocage compatibles horloge commune et règles de tous acteurs. Serveur futur avance autoritaire ; pas de pause ou accélération individuelle.

## Arbitrage
Retenir horloge commune et avance explicite en solo/LAB ; rejeter temps par joueur, économie gelée à la déconnexion et accélération locale de détention. Cadence finale et bornes anti-blocage à choisir sur essais avant réception.

## Recette
Rejeu continu/segmenté identique; échéances cohérentes; cadence sans effet métier; absence sans mandat ne crée pas d'acte; annulation avance sûre; pas d'immunité cachée.

[Atelier détaillé](../workshops/v0.20/02-temps-et-absence.md) · [Spécification](../specs/V0.20.md).
