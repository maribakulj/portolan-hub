# Portolan

Poser la même demande à plusieurs collections patrimoniales, et montrer ce que chacune laisse trouver. La question de recherche et le plan
sont dans [SPEC.md](SPEC.md). La version 1 interroge le catalogue général de la BnF, le Rijksmuseum et le Met.

Première mesure, sur 50 estampes conservées dans les trois : [résultats](etape-3/RESULTATS.md), [données](etape-3/donnees/LISEZMOI.md),
[article en version de travail](etape-4/ARTICLE.md). Elle est provisoire : personne n'a encore relu les appariements.

```bash
uv sync
```
```bash
uv run portolan chercher --titre Melencolia --artiste Dürer --periode 1514
```

| commande | ce qu'elle fait |
|---|---|
| `portolan chercher [SOURCE…] --titre … --artiste …` | envoie la demande à chaque source, sans fusionner ni reclasser ; dit ce qui n'a pas pu être demandé |
| `portolan notice SOURCE ID` | rend la notice telle que la source la donne |
| `portolan capacites SOURCE` | affiche ce que la dernière sonde a constaté, avec les dates |
| `portolan sonder [SOURCE…] --vers DOSSIER` | refait la sonde ; plusieurs minutes pour la BnF |

`--journal DOSSIER` enregistre les réponses brutes, `--rejouer DOSSIER` les relit sans réseau, `--json` donne tout. Codes de sortie : 3 si une
source est en panne, 4 si une source refuse, 2 si la commande est invalide ou absente du journal, 0 sinon. Zéro résultat est une réponse, pas une erreur.

En Python :

```python
from portolan import Demande, Reponse, ouvrir

r = ouvrir("met").chercher(Demande(titre="Melencolia", periode=(1514, 1514)))
if isinstance(r, Reponse):
    print(r.total, r.sens_du_total, r.non_traduits)
```

Tests, hors ligne : `uv run pytest`.
