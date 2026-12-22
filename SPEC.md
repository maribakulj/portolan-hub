# Portolan : ce que chaque institution laisse trouver

Version 2, 22 décembre 2026. Remplace la « spécification de refonte et programme de recherche » 1.0, gardée comme réserve d'idées.
Proposition : rien n'est encore construit, et les seuils sont à valider.

## 1. La question

Interroger plusieurs institutions à la fois existe déjà. Les outils qui le font rendent une liste unique, et un résultat vide y passe
pour une absence. Portolan fait l'inverse : il pose la même demande à chaque institution et montre ce qu'elle laisse trouver, à qui,
et pourquoi le reste échappe.

> **À œuvre également conservée, de quoi dépend qu'elle soit trouvable : de l'institution, de l'usage, ou de leur rencontre ?**

Portolan est donc deux choses qui se tiennent : une expérience, et le petit SDK multi-sources qu'elle exige.

**Un exemple réel.** *Melencolia I* de Dürer, rang de la première notice portant ce titre et attribuée à Dürer
([sonde](spikes/melencolia/sonde.py), [sortie](spikes/melencolia/sortie.txt)) :

| demande | BnF, catalogue général | Rijksmuseum, titre | Met | V&A | Art Institute of Chicago |
|---|---|---|---|---|---|
| « Melencolia » | 5 | photographies seulement | 2 | 1 | 1 |
| « La Mélancolie Dürer » | 1 | 0 résultat | non trouvée | 0 résultat | 21 |
| « Melancholy Dürer » | 0 résultat | 0 résultat | 1 | 1 | 22 |
| critère inexistant | diagnostic et 0 résultat | refus (400) | ignoré en silence | ignoré en silence | ignoré en silence |

Le Rijksmuseum conserve deux épreuves, dont la notice porte le nom « Melencolia I ». La recherche par ce titre ne les renvoie pas :
elle ne donne que trois reproductions photographiques. Le tableau envoie le même texte partout, ce qui désavantage un filtre de titre ;
mais titre et auteur placés chacun dans leur filtre donnent encore zéro pour « Melencolia I », « Mélancolie » et « Melancholy ». On atteint
les épreuves par « Melancholie », ou par l'auteur et la date. Un portail fédéré conclurait à une absence. C'est cette erreur que
Portolan mesure.

## 2. Pourquoi des estampes

Si une source rend 200 résultats et une autre 40, on ne sait pas si l'écart vient du fonds ou de la recherche. Une estampe existe en
plusieurs épreuves, conservées dans plusieurs institutions. En partant d'œuvres dont la conservation est établie dans chacune, on tient
le fonds constant : tout échec vient de la description, de la recherche ou de l'usage.

## 3. L'expérience

**Œuvres témoins.** 50 estampes conservées dans les trois sources, pour moitié célèbres, pour moitié ordinaires. Elles sont recrutées
**sans passer par les recherches évaluées**, sinon on ne garderait que ce qui se trouve déjà : export CSV du Met, moissonnage OAI-PMH du
Rijksmuseum, numéros de catalogues raisonnés. Chaque appariement est vérifié par deux personnes ; copies, reproductions et recueils
sont écartés ou codés à part. La BnF décrit certaines estampes par boîtes entières (« Boîte 1 : Bartsch 1 à 19 ») : ces cas forment
une catégorie, pas un échec de recherche. L'étape 0 a montré que c'est le cas le plus fréquent : sur douze artistes, trois seulement ont l'essentiel de
leurs planches décrites à la pièce avec un numéro de Bartsch.

**Pas toutes par Bartsch** (adopté le 22 décembre 2026, après le pilote). Recruter par ce numéro garantit d'avance le succès de l'usage
spécialiste à la BnF et favorise les notices bien décrites. Une partie des œuvres viendra donc d'une voie qui n'utilise aucun numéro de
catalogue, fixée avant le tirage. La voie de recrutement est conservée pour chaque œuvre et les résultats sont donnés séparément ; l'usage
spécialiste ne se compare entre sources que sur les œuvres recrutées sans numéro, dont le numéro est cherché après coup.

**Sources.** BnF (catalogue général, SRU), Rijksmuseum (Search API) et Met (API de collection, v1.1). Elles sont accessibles sans clé et
aussi différentes que possible : index nommés, filtres stricts, plein texte. V&A et Chicago restent en réserve.

**Usages.** Quatre façons de demander, écrites par règle avant toute exécution et tirées d'une autorité extérieure aux trois sources :

| usage | demande |
|---|---|
| grand public | titre courant et nom de l'artiste, en français, en anglais et en néerlandais |
| spécialiste | numéro de catalogue raisonné |
| historien de l'art | sujet, rôle (graveur ou inventeur) et période, sans titre, dans les trois langues |
| programme | artiste, rôle, type et période : ce qui se demande sans dépendre d'aucune langue |

Chaque demande est envoyée deux fois : en texte identique partout, puis traduite au mieux pour chaque source. L'écart entre les deux dit
ce que coûte une fédération naïve.

Chaque source a ainsi une formulation dans sa langue et deux dans une autre ; les taux sont donnés séparément pour les deux cas. Le pilote,
sans néerlandais, condamnait le Rijksmuseum. Les mots néerlandais viennent d'une autorité extérieure au Rijksmuseum. **Elle reste à
trouver avant de figer le protocole.**

L'usage inclut la lecture du résultat. Le [test préalable](spikes/exp-a/RESULTATS.md) l'a montré : dans le Dublin Core de la BnF, 39
graveurs sur 40 sont repérables pour qui lit les libellés, aucun pour qui exige un champ dédié.

**Issue, pour chaque triplet œuvre × source × usage.**

| issue | sens |
|---|---|
| trouvée | dans les 10 premiers résultats ; le rang exact est conservé |
| enfouie | renvoyée, mais au-delà de 10 |
| introuvable | la demande est comprise, l'œuvre conservée n'est pas renvoyée |
| indemandable | la source n'offre pas ce critère, ou l'ignore |
| indéterminée | panne, quota, réponse tronquée ; jamais comptée comme un échec |

« Absente » n'est pas une issue possible : la conservation est établie d'avance.

**Listes rangées par identifiant** (règle adoptée le 22 décembre 2026, avant le pilote). Certaines réponses ne sont pas classées : au
Rijksmuseum, et au Met dans la recherche par artiste, les notices sortent par numéro croissant, et le rang n'y mesure rien. L'œuvre
renvoyée y est alors *trouvée* si la liste entière tient en 10 résultats, *enfouie* sinon ; aucun rang n'est conservé. L'ordre est jugé sur
chaque réponse reçue, pas décidé d'avance par source.

**Usage programme.** Il énumère au lieu de viser : un seuil de 10 ne lui convient pas. L'œuvre est *trouvée* si elle est dans la liste entière
que la source permet d'atteindre, *introuvable* sinon. La longueur de la liste est donnée à côté.

**Cause d'un échec**, attribuée par une suite fixe de contrôles, dans cet ordre :
1. la source ne reçoit pas le critère qui désigne l'œuvre (titre, sujet, numéro) et rend une liste trop longue ; ou elle refuse la demande ;
   ou elle n'a pas de plein texte et cherche dans un champ plus étroit → **critère**. Un critère perdu élargit la liste : il n'explique jamais à
   lui seul une absence ;
2. des mots de la demande manquent dans la notice, lue par son identifiant : elle est dans une autre langue → **langue** ; elle dit la même
   chose en d'autres mots de la même langue → **vocabulaire** ; elle ne le dit pas → **description** ;
3. l'information y est, mais une demande qui la vise ne renvoie pas la notice → **indexation** ;
4. la notice revient au-delà du seuil, ou dans une liste trop longue que la source ne classe pas → **classement**.

Cette suite a été révisée d'après les échecs du [pilote](etape-2/RESULTATS.md) : l'étape 3 doit l'éprouver sur d'autres œuvres, avec la même
limite d'un échec sur cinq sans cause. Près de la moitié des échecs portent plusieurs signes, et la cause retenue dépend alors de l'ordre des
contrôles : on publie aussi tous les signes relevés.

**Hypothèses.**
- **H1.** L'ordre des institutions change selon l'usage. Réfutée si le même ordre vaut pour les quatre usages : un score unique suffirait.
- **H2.** La majorité des échecs vient du critère, de la langue, du vocabulaire, de l'indexation ou du classement, et non de la description.
  Réfutée si la description en explique la moitié ou plus. L'enjeu est pratique : on n'y remédie pas de la même façon.

**Mesures.** Taux de réussite à 10 et à 50 par source et usage, avec la part jugée sur la longueur de la liste (la même règle vaut à 50) ;
répartition des causes et signes relevés ; et le **taux de fausses absences** d'une
fédération naïve, qui envoie le même texte partout et lit « 0 résultat » comme « n'existe pas ». Intervalles par rééchantillonnage des
œuvres, car les demandes sur une même œuvre ne sont pas indépendantes. Aucun palmarès général des institutions.

## 4. L'instrument

Un paquet Python et une commande `portolan`. Trois opérations par source :

- `capacites()` : critères offerts, type de recherche, plafonds, comportement devant un critère inconnu ;
- `chercher(demande)` : résultats dans l'ordre de la source, jamais fusionnés ni reclassés ;
- `notice(id)` : la notice d'origine, telle que reçue.

Quatre règles font la différence avec un client fédéré ordinaire :
1. **Les capacités sont testées, pas déclarées.** `portolan sonder` envoie des critères et des valeurs impossibles, et date ce qu'il
   observe. Les API bougent : la recherche v1 du Met a été retirée le 1er octobre 2026.
2. **Rien n'est abandonné en silence.** Toute réponse dit la requête réellement envoyée, les critères non traduits et ce que son total
   signifie. À Chicago, ce total est resté à 133 668 pour toutes nos demandes.
3. **Une panne n'est pas un zéro.** Les deux ont des types distincts.
4. **Pas de notice pivot.** On compare des issues, pas des notices réécrites dans un modèle commun.

Chaque exécution garde les réponses brutes et leur date ; l'analyse se rejoue hors ligne sur des fichiers. Le contrat doit pouvoir servir
à d'autres collections patrimoniales ; **la version 1 n'en couvre que trois.**

Du prototype, on reprend l'idée du registre, `Source` et `Capability`. On laisse l'API web, la console, le modèle `Result` et la fusion.
`gallica-sdk` servira si Gallica devient une source ; il ne couvre pas le catalogue général. Palomar et Oedipamaas ne sont pas requis.

## 5. Étapes et arrêts

| étape | produit | on s'arrête ou on révise si |
|---|---|---|
| 0. Recrutement ([fait](etape-0/RESULTATS.md), seconde lecture due) | 10 œuvres appariées à la main dans les trois sources | la voie indépendante ne donne pas 10 œuvres vérifiées : changer de source ou de type d'objet |
| 1. Instrument ([fait](etape-1/RESULTATS.md)) | trois sources, `sonder`, `chercher`, `notice`, tests hors ligne | une source ne permet pas de relire une notice par identifiant |
| 2. Pilote ([fait](etape-2/RESULTATS.md), relecture due) | 10 œuvres × 3 sources × 4 usages, relu à la main | la suite de contrôles laisse plus d'un échec sur cinq sans cause |
| 3. Mesure | autorité néerlandaise et voie de recrutement choisies, protocole figé, 50 œuvres, résultats et données | plus d'un échec sur cinq sans cause |
| 4. Article | une question, un jeu de données, un instrument | — |

**Garde-fou.** Aucune source, commande ou intégration ne s'ajoute avant la fin de l'étape 3 si une hypothèse du § 3 ne l'exige pas. Une
bonne idée hors de ce cadre va dans une liste, pas dans le code.

**Hors périmètre :** portail, interface web, moteur de recherche, dédoublonnage, LLM, serveur MCP, analyse d'image.

## 6. Travaux voisins, à lire avant toute revendication

Repérés par une recherche rapide, connus ici par leurs résumés seulement :
- *retrievability*, ou biais d'accès dans les bibliothèques numériques : [Traub et al.](https://ir.cwi.nl/pub/24651), presse numérisée néerlandaise ;
  [Jahani et al., 2024](https://strathprints.strath.ac.uk/88797/), bibliothèque numérique vue depuis les moteurs externes ;
- audit d'interfaces : [91 sites de musées suédois et 9 services transversaux](https://doi.org/10.1108/JD-05-2021-0094), jugés sur 21 critères ;
- appariement d'estampes entre musées : [ukiyo-e, bases néerlandaises et japonaises](https://dh2016.adho.org/abstracts/409).

La place à vérifier est à leur croisement : la même œuvre, plusieurs institutions, plusieurs usages, et une cause à chaque échec.

## 7. Décisions à prendre

0. Les œuvres conservées dans un recueil sans notice propre : les laisser hors de l'expérience, ou mesurer à part cette première barrière ?
   Recommandation : à part, comme un simple décompte par artiste, sans élargir la version 1.
1. Les trois sources : BnF, Rijksmuseum, Met ?
2. L'autorité qui fournit titres et variantes : catalogues raisonnés (Bartsch, Hollstein), Wikidata, ou les deux ?
3. Qui est la seconde personne pour les appariements ?
4. Le seuil de 10 résultats convient-il aux trois usages qui visent une œuvre ? Pour « programme », c'est tranché : la liste entière.
5. Quelle autorité pour les titres et sujets néerlandais, et quelle voie de recrutement sans numéro de catalogue ?
