# Étape 0 : résultats

22 décembre 2026. Règles et écarts : [PROTOCOLE.md](PROTOCOLE.md). Dossier à relire : [RELECTURE.md](RELECTURE.md).

**La voie indépendante fonctionne : dix estampes sont proposées dans les trois sources, sans avoir utilisé les recherches de titre ou de sujet.**
Mais elle ne fonctionne que pour les artistes que la BnF catalogue planche par planche, et il manque la seconde lecture.

## Ce qui a été fait

| | Rijksmuseum | Met | BnF |
|---|---|---|---|
| voie | moissonnage OAI-PMH, 12 809 notices | export CSV, 131 088 estampes | relevé par auteur, une requête à la fois |
| numéro de Bartsch | oui, 2 669 notices | **jamais** | oui, si la planche a sa notice |
| appariement | clé commune avec la BnF | titre, puis image | clé commune avec le Rijksmuseum |

**Premier tirage** (six artistes au hasard) : 2 œuvres, toutes deux de Schongauer. Pour Pencz, Lievens, Dusart, Lucas de Leyde et Burgkmair, aucun
numéro tiré n'a de notice BnF correspondante (deux numéros coïncident, pour d'autres planches).

**Recensement des douze artistes éligibles.** Planches de la BnF décrites à la pièce avec un numéro de Bartsch :

| artiste | Rijksmuseum | BnF | numéros communs |
|---|---|---|---|
| Dürer | 145 | 151 | 143 |
| Raimondi | 200 | 319 | 177 |
| Schongauer | 79 | 112 | 79 |
| les neuf autres | de 12 à 166 | de 0 à 5 | 6 au total, dont au moins 2 faux |

Pour ces neuf-là, le catalogue de la BnF donne surtout des recueils (« Oeuvre de Georges Pencz »). Les estampes y sont peut-être, mais aucune notice
ne les nomme. Chez Dürer, un même numéro désigne parfois un cuivre et un bois ; 399 numéros communs ne font donc pas exactement 399 planches.

**Second tirage** (Dürer, Raimondi, Schongauer) : 12 candidats examinés, 8 retenus. Écartés :
- Schongauer B. 41 : pas d'épreuve repérée au Met d'après le titre ;
- Raimondi B. 489 : notice concordante au Met, mais sans image, donc non vérifiable ;
- Dürer B. 158 : donné à Dürer par le Rijksmuseum, à son école par la BnF et le Met ;
- Raimondi B. 200 : pas de notice BnF repérée.

**Notoriété** : une seule œuvre sur dix (*Saint Eustache*) a un article Wikipédia, d'après Wikidata. Le hasard donne des œuvres ordinaires ; la moitié
célèbre voulue par la spec devra être tirée à part.

## Ce que cela a appris

- **Le numéro seul ne suffit pas.** La BnF donne « Bartsch 80 » à une *Sophonisbe* de Pencz ; au Rijksmuseum, c'est *Horatius Coclès*. De même, « Bartsch 14 »
  chez Lucas de Leyde désigne *Les douze rois d'Israël* à la BnF, *Lamech et Caïn* à Amsterdam.
- **Le nom non plus.** Mon premier recensement donnait 0 planche de Lucas à la BnF : il cherchait « Lucas van Leyden », elle écrit « Lucas de Leyde ». Il y en a 5.
  C'est une fausse absence, commise dans l'outil censé les mesurer.
- **Ni le titre.** Pour Lievens B. 23, trois « Bust of an Old Man » et bustes voisins au Met ; aucun n'est la bonne planche.
- **Ni les dimensions.** Pour Raimondi B. 389, le Met annonce 40,8 × 27,5 cm au lieu de 22 × 11 ; l'image est pourtant la bonne.
- **Le Met ne donne aucun numéro de catalogue raisonné** dans son export ni dans la notice d'API consultée. La demande du spécialiste y est donc
  probablement « indemandable » par l'API : à tester au pilote.
- **L'API de la BnF est instable** : connexions coupées au hasard. Sans la règle « une panne n'est pas un zéro », elles auraient passé pour des absences.

## Limites

- La BnF n'a pas été vérifiée par l'image : l'appariement y repose sur le numéro, le sujet, la technique et les dimensions.
- Une copie fidèle peut échapper à la comparaison de deux vignettes. C'est l'objet principal de la seconde lecture.
- Le relevé BnF passe par l'index auteur : les œuvres retenues y sont trouvables par le nom de l'artiste, par construction. Il ne faudra pas compter
  cela comme un succès de la recherche.
- La même remarque vaut pour le numéro de Bartsch à la BnF et au Rijksmuseum, puisqu'il a servi à choisir les œuvres.
- Dix œuvres, trois artistes, 1470-1530 : assez pour le pilote, trop étroit pour conclure sur « les collections patrimoniales ».

## Rejouer

La moisson du Rijksmuseum se refait avec `moisson.py`, ajouté après coup : ses trois premières pages redonnent les notices du recrutement.
Le tirage et le recensement se rejouent avec `tirage.py`, `releve_bnf.py`, `recensement.py`, puis `dossier.py`. La moisson brute (125 Mo) et
l'export du Met (342 Mo) ne sont pas versés ; `donnees/` garde les candidats, les notices BnF réduites et les dix œuvres.
