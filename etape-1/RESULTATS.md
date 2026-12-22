# Étape 1 : l'instrument

22 décembre 2026. Trois sources, quatre commandes, 84 tests hors ligne. La condition d'arrêt n'est pas atteinte : les **32 notices** des dix
œuvres se relisent par leur identifiant dans les trois sources (`relecture.py`, sortie dans `relecture.txt`). Pour la BnF et le Rijksmuseum,
le numéro de Bartsch est retrouvé dans la notice relue. Pour le Met, qui n'en publie pas, le contrôle porte sur l'identifiant et l'artiste ;
que l'objet soit la bonne œuvre repose toujours sur l'appariement de l'étape 0.

## Ce que la sonde a constaté

Chaque critère est envoyé avec une valeur plausible, puis avec une valeur impossible. Les observations datées sont dans
`src/portolan/observations/`.

| critère | BnF | Rijksmuseum | Met |
|---|---|---|---|
| mots partout | oui | **aucun plein texte** ; reporté sur le titre | oui |
| titre, artiste | oui | oui | oui, mais **un seul des deux à la fois** |
| sujet | oui | mots de la description, surtout en néerlandais | étiquettes |
| rôle | oui | non | non |
| période | oui | par motif : 1514-1516 devient \*151?\* (corrigé à l'étape 2) | oui |
| type | image fixe, plus large que l'estampe | oui | oui |
| numéro de catalogue | mots dans toute la notice | **non, alors que la notice le contient** | non, et la notice ne le donne pas |
| paramètre inconnu | ignoré en silence ; un index inconnu est refusé | refusé | **ignoré en silence** |
| tous les mots exigés | oui | oui | **non** dans la recherche générale, oui avec `title=true` |
| ordre des résultats | propre à la source | **par identifiant** | propre à la source, sauf par artiste : par identifiant |

## Ce que cela change pour l'expérience

**Au Rijksmuseum, le rang ne mesure rien.** Les résultats y sont rangés par numéro. La spec compte une œuvre « trouvée » si elle
est dans les 10 premiers résultats, « enfouie » au-delà : ici, cela mesurerait la place du numéro, pas la qualité de la recherche. La même chose vaut pour la recherche par artiste au Met.
Le § 3 de la spec prévoit désormais ce cas : dans une telle liste, l'œuvre est « trouvée » si la liste entière tient en 10 résultats.

**Au Met, un total élevé peut venir de la question.** « Melencolia Dürer » donne 7 notices, « Melencolia Dürer engraving » 551. Être plus précis
élargit la liste, alors que cela la réduit ailleurs. Chaque réponse de l'instrument dit donc ce que son total compte.

**Le Met ne sait pas chercher un titre et un artiste ensemble.** Ajouter `title=true` à `artistOrCulture=true` ne change pas le total. L'usage
« grand public » y passera par la recherche générale, et l'instrument le signale.

**Une même demande, trois réponses.** Titre « Melencolia », Dürer, 1514, Bartsch 74 : 2 notices à la BnF, 4 au Met sans le numéro, 0 au
Rijksmuseum, où l'estampe est décrite sous « Melancholie ». Cette recherche est enregistrée dans `tests/journaux/`.

## Limites

- Une sonde constate un comportement sur un ou deux exemples, un jour donné. Elle ne prouve pas qu'un critère est bien indexé partout.
- « Ordre par identifiant » est jugé sur les 50 premiers résultats au plus, et pas en dessous de 8.
- La BnF coupe souvent les connexions. L'instrument n'y envoie qu'une requête à la fois et recommence ; la sonde y prend plusieurs minutes.
- Le classement en trouvée, enfouie, introuvable, indemandable ou indéterminée n'est pas fait : c'est l'étape 2.
