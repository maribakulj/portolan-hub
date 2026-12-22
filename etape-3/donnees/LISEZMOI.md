# Le jeu de données

Cinquante estampes conservées à la fois par la BnF, le Rijksmuseum et le Met, les demandes envoyées pour les trouver, et ce que chaque institution a répondu le 22 décembre 2026.

| fichier | contenu |
|---|---|
| `../demandes.json` | pour chaque œuvre : artiste, titre et sujet en trois langues, numéro de catalogue, période, rôle, et les notices à retrouver dans chaque source (`cibles`) |
| `oeuvres.json` | l'appariement : notices des quatre institutions, images comparées, raisons |
| `traductions.json` | titres et sujets rendus par le traducteur isolé, avec leur statut (`usuel` ou `traduit`) |
| `issues.json` | **2 478 lignes**, une par demande : `oeuvre`, `voie`, `source`, `formulation`, `version` (naïve ou traduite), `demande`, `total` rendu, `ordre` de la liste, `rang`, `issue_liste` (seuil 10), `issue_liste_50`, `perdus` (critères que la source ne reçoit pas), `url`, et pour un échec `controles` : tous les signes de cause |
| `lecture.json` | les 284 cas lus : mots absents de la notice, réponses des deux lecteurs automatiques, verdict |
| `bilan.md`, `bilan.json` | tous les tableaux, produits par `../bilan.py` |
| `noms.json` | contrôle hors protocole sur la forme du nom de deux artistes |
| `journal.tar.xz` | les réponses brutes, avec adresse, heure et code ; les recherches reposées (`stabilite.jsonl`) ; une réponse écartée (`ecartes.jsonl`) ; les contrôles hors mesure (`noms/`, `verif/`) |
| `ordre.json`, `voie_a.json` | le tirage |

Tout recalculer sans réseau, depuis la racine du dépôt :

```bash
mkdir -p /tmp/journal && tar -xJf etape-3/donnees/journal.tar.xz -C /tmp/journal
```
```bash
uv run python etape-3/mesure.py /tmp/journal --rejouer && python3 etape-3/bilan.py
```

**À savoir avant de réutiliser.** Aucune personne n'a relu les appariements ni les lectures. Les notices citées appartiennent aux institutions qui les publient ; leurs conditions de
réutilisation sont à vérifier avant tout dépôt dans une archive.
