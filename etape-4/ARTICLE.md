# Conservée partout, trouvable selon qui demande

**Cinquante estampes cherchées dans trois institutions, sous quatre usages et en trois langues**

*Version de travail, 22 décembre 2026. Ne pas soumettre en l'état : voir « Ce qui manque » à la fin.*

## Résumé

Les portails qui interrogent plusieurs institutions rendent une liste unique, et un résultat vide y passe pour une absence. Nous avons cherché cinquante estampes, dont la Bibliothèque
nationale de France, le Rijksmuseum et le Metropolitan Museum of Art conservent chacun une épreuve, avec les mêmes demandes, dans leurs interfaces de recherche publiques. Quatre usages
sont imités : le grand public, le spécialiste, l'historien de l'art et le programme informatique. À fonds égal, un texte envoyé à l'identique ne ramène rien dans 60 % des cas (43 % dans la langue de l'institution).
La réussite dépend à la fois de l'institution et de l'usage, et un cinquième à un tiers de l'écart ne tient qu'à leur rencontre : la BnF trouve par numéro de catalogue 63 % des œuvres, où les deux
autres n'en trouvent aucune ; le Met en trouve par le titre anglais 84 %. Pour ces œuvres, toutes décrites à la pièce,
les échecs viennent rarement d'une notice muette : 2 % sur l'ensemble, 4 % quand on demande dans la langue de la source, 31 % si l'on y ajoute les notices qui disent la même chose en d'autres mots. Ils viennent de la langue,
dès que la demande est étrangère, et d'une information présente dans la notice mais absente du champ interrogé. Notre première hypothèse, un ordre des institutions qui s'inverse selon l'usage, reste indécise selon la règle fixée d'avance.

## 1. La question

Si une institution rend 200 estampes pour une demande et une autre 40, l'écart peut venir de ce qu'elles possèdent ou de ce que leur recherche laisse voir. On ne peut pas trancher en
comparant des nombres. L'estampe offre une issue : une même planche a été tirée en plusieurs épreuves, dispersées dans plusieurs cabinets. En partant de planches dont on sait que
chaque institution garde une épreuve, tout échec vient de la description, de la recherche ou de la façon de demander.

Nous demandons donc : à œuvre également conservée, de quoi dépend qu'elle soit trouvable ? De l'institution, de l'usage, ou de leur rencontre ?

Deux hypothèses ont été fixées avant la mesure. **H1** : l'ordre des institutions change selon l'usage ; si elle est fausse, un score unique par institution suffirait. **H2** : la
description n'explique pas la majorité des échecs. L'enjeu est pratique, car on ne répare pas de la même façon une notice pauvre et un moteur qui ignore une notice riche.

## 2. Ce qui existe

Traub et al. (2016) ont mesuré l'inégalité d'accès aux documents dans la presse numérisée néerlandaise : avec des requêtes réelles et dix résultats, plus de neuf documents sur
dix ne sortent jamais. Jahani et al. (2024) étendent la démarche à une bibliothèque numérique vue depuis un moteur externe, et séparent ce qui n'est pas indexé de ce qui est mal classé.
Ces travaux portent chacun sur une seule collection. Golub et al. (2022) comparent 91 musées suédois et 9 services transversaux, mais sur les fonctions offertes, sans y chercher d'œuvre.
Kimura et al. (2016) rapprochent les mêmes estampes japonaises d'un musée à l'autre et évaluent leur propre algorithme, pas les moteurs des musées.

Deux travaux sont plus proches. Behnert et Lewandowski (2017) classent les causes de 314 recherches infructueuses de documents connus dans un catalogue ; la première est que le document n'est pas
possédé, ce que notre plan exclut d'avance. Singley (2014) a soumis à huit bibliothèques une dizaine de recherches, en grande partie les mêmes, dans un billet qu'elle présente comme sommaire. Un
mémoire de Wells-Angerer (2005) teste des termes pour retrouver des œuvres dans des collections de musées en ligne ; nous n'avons pu en lire que le résumé.

À notre connaissance, aucune étude publiée ne cherche les mêmes œuvres, dont la conservation est vérifiée partout, dans les services de recherche de plusieurs institutions patrimoniales,
sous plusieurs usages et plusieurs langues, en donnant une cause à chaque échec. C'est cette combinaison que nous proposons. Nos recherches bibliographiques n'ont pas couvert Scopus ni Web of Science.

## 3. La méthode

**Les œuvres.** Vingt planches de Dürer, Marcantonio Raimondi et Martin Schongauer ont été recrutées par leur numéro dans le catalogue de Bartsch. Trente autres, de Bellange à
Toulouse-Lautrec, l'ont été sans aucun numéro, par l'artiste, le sujet, la date, les dimensions et l'image. La distinction importe : recruter par numéro garantit d'avance le succès du spécialiste. Son
usage n'est donc comparé que sur les trente secondes. Toutes les épreuves d'une planche comptent comme bonnes réponses.

**Les demandes.** Aucun mot ne vient des trois institutions. Le titre anglais et le numéro viennent de l'Art Institute of Chicago, qui conserve aussi chaque planche. Les titres et sujets français et
néerlandais viennent d'un modèle de langue isolé, qui n'a vu ni notice ni hypothèse et donnait le titre usuel s'il en connaissait un.

| usage | ce qui est demandé |
|---|---|
| grand public | le titre et l'artiste, en français, en anglais, en néerlandais |
| spécialiste | l'artiste et le numéro de catalogue raisonné |
| historien de l'art | le sujet, le rôle et la période, dans les trois langues |
| programme | l'artiste, le rôle, le type et la période, sans mot d'aucune langue |

Chaque demande part deux fois : en texte identique partout, comme le ferait une fédération naïve, puis traduite dans les critères de chaque interface.

**L'issue.** Une œuvre est *trouvée* si une épreuve figure dans les dix premiers résultats, ou dans une liste de dix au plus quand la source range par identifiant et non par pertinence. L'usage
programme énumère au lieu de viser : l'œuvre y est trouvée si elle est dans la liste entière. Une panne n'est jamais un échec.

**La cause.** Chaque échec passe par une suite fixe de contrôles, qui relit la notice par son identifiant. La source reçoit-elle le critère qui désigne l'œuvre ? Les mots demandés sont-ils dans la notice ? Sinon,
est-elle dans une autre langue, dit-elle la même chose autrement (*vocabulaire*), ou ne le dit-elle pas (*description*) ? S'ils y sont, le champ visé la rend-il (*indexation*) ? Revient-elle trop loin
(*classement*) ? Les 284 cas à lire l'ont été par deux instances séparées d'un modèle de langue, à qui l'on n'a dit ni la source ni les hypothèses.

**L'ordre des opérations.** Un pilote sur dix œuvres, exclues ensuite, a servi à corriger cette suite. Le protocole et ses règles de décision ont été versés dans un dépôt public avant l'envoi,
l'analyse avant la lecture des résultats. Les intervalles à 95 % viennent de 10 000 rééchantillonnages des œuvres.

## 4. Les résultats

Les 2 478 demandes ont toutes reçu une réponse exploitable. Les 1 339 recherches revenues vides ont été reposées le même jour, avec 120 autres : aucun total n'a changé.

**Une fédération naïve affirme des absences fausses.** Sur 1 200 demandes au texte identique, 714 rendent zéro résultat pour une œuvre conservée : 60 %. L'API du Rijksmuseum, qui
n'a pas de champ de texte libre, y contribue le plus (391 sur 400). La BnF et le Met en donnent 40 % chacun, mais la moyenne
cache la langue. Dans celle de l'institution, la BnF se trompe 6 fois sur 100 et le Met 26 ; dans une langue étrangère, 74 et 56.

**L'institution seule n'explique pas l'écart.** Le tableau donne les œuvres trouvées quand la demande est traduite pour la source et posée dans sa langue.

| usage | BnF | Rijksmuseum | Met |
|---|---|---|---|
| grand public | 72 % [60–84] | 18 % [8–28] | 84 % [74–94] |
| spécialiste | 63 % [47–80] | 0 % | 0 % |
| historien de l'art | 28 % [16–40] | 12 % [4–22] | 14 % [6–22] |
| programme | 82 % [72–92] | 82 % [72–92] | 92 % [84–98] |

L'usage porte 63 % de la variation entre ces cases [53–72], l'institution 15 % [10–23], et leur rencontre 21 % [14–30]. Cette avance de l'usage est fragile : elle tient au programme, jugé sur
la liste entière, donc plus facile à réussir. Sans lui, calcul fait après coup, l'institution et l'usage portent chacun 36 % [25–48] et leur rencontre 28 % [18–40]. Ce qui résiste, c'est la rencontre. Un
score par institution l'effacerait.

**L'inversion attendue n'est pas établie.** Le Met devance la BnF pour le grand public et le programme, et la suit pour les deux autres usages. Mais la règle demandait deux écarts nets de sens contraire, et
l'avance du Met ne l'est pas : 12 points [−4 ; 28] et 10 points [−2 ; 22]. H1 est donc **indécise**.

**Parmi des œuvres décrites à la pièce, les notices sont rarement muettes.** Sur 855 échecs de demandes traduites, la description en explique 2 % [1–3]. H2 est **soutenue**. La langue en cause 51 %, l'indexation 22 %, le vocabulaire
11 %, le critère 10 %, le classement 4 %. Ces parts dépendent de notre plan : 531 de ces échecs viennent de demandes en
langue étrangère, où un mot absent est presque toujours compté comme langue. Dans la seule langue de la source, la description monte à 4 %, et à 31 % si l'on y joint le vocabulaire.

L'indexation mérite un exemple. Le Rijksmuseum donne deux titres à une estampe de Corot : « Filosofen of mannen bij een groep bomen » et « Le repos des philosophes ». Les deux s'affichent ; seul le
premier se cherche (vérifié à part, après la mesure). De même, « Édouard Manet » n'y rend rien et « Edouard Manet » en rend dix-huit.

## 5. Calculs faits après coup

Ils n'étaient pas prévus et ne changent pas les verdicts. Outre les deux qui suivent, trois autres sont cités à leur place : la décomposition sans l'usage programme (§ 4), la part
des œuvres rendues par les trois institutions à la fois (§ 6) et le compte des numéros absents du Met (§ 7).

*À langue constante*, sur les trente mêmes œuvres, l'ordre s'inverse nettement. Par le titre anglais, le Met en trouve 77 % et la BnF 23 %. Par l'artiste et le numéro, la BnF en trouve 63 % et le Met aucune.
Notre règle ne regardait que la langue de chaque source et passait à côté.

*La forme du nom.* Nos noms venaient de Wikidata, dont « Jean-Baptiste Camille Corot ». La BnF reconnaît les variantes. Le Rijksmuseum et le Met s'en tiennent davantage à la forme qu'ils écrivent. Avec
celle du Rijksmuseum pour Corot et Manet, l'usage programme y passe de 82 à 98 %, et au Met de 92 à 100 %. Les inversions deviennent alors nettes. Deux noms sur douze suffisent donc à
déplacer un verdict : c'est une mise en garde pour ce type d'étude autant qu'un résultat.

## 6. Ce qu'on peut en tirer

Pour qui construit un portail, « 0 résultat » ne devrait jamais s'afficher seul. Il faudrait dire quelle demande est partie, dans quel champ, et quels critères ont été perdus. Pour une institution, les
gains semblent proches : chercher dans tous les titres que la notice affiche, ignorer les accents, accepter les variantes de noms, ouvrir à la recherche les numéros de catalogue déjà écrits. Aucune de
ces mesures ne demande de décrire à nouveau les œuvres. La langue est plus difficile. Par le titre et l'artiste, dans une langue donnée, au plus 2 % des œuvres sortent des trois institutions ; par
l'artiste, le type et la période, 68 %. Mais cette voie rend des listes d'une centaine de notices, où il reste à reconnaître la bonne.

## 7. Limites

- **Nos demandes sont construites.** Traub et al. montrent que des requêtes simulées ne remplacent pas des requêtes réelles. Nos usages sont des hypothèses sur des lecteurs, pas des lecteurs.
- **Nous mesurons des API un jour donné**, pas les sites que voit le public.
- **Les œuvres favorisent le succès**, et H2 avec lui. Elles sont largement conservées, ont été repérées en partie par les mots de leurs titres, et ont toutes une notice propre dans chaque institution.
  Or la BnF décrit beaucoup d'estampes par boîtes ou recueils entiers : ces œuvres-là, où la description fait vraiment défaut, sont hors de l'étude.
- **L'anglais part avec un avantage** : ses titres sont ceux d'un musée, les autres viennent d'un modèle. Dix-huit titres sur cinquante sont identiques à ceux du Met.
- **Le traducteur connaissait plus de titres usuels en français (36) qu'en néerlandais (11).** Pour les seuls titres traduits mot à mot, la BnF tombe à 29 % et le Rijksmuseum à 10 %.
- **La cause retenue dépend de l'ordre des contrôles.** Beaucoup d'échecs portent plusieurs signes ; tous sont publiés. Si l'on tient, après coup, l'absence des numéros au Met pour un silence de la description et que l'on y
  joint le vocabulaire, la part atteint 45 % [39–51] dans la langue de la source.
- **Les deux lecteurs automatiques sont d'accord 284 fois sur 284.** Issus du même modèle, ils peuvent se tromper ensemble. Le nom de
  l'institution ne leur était pas donné, mais certaines notices la trahissent.

## 8. L'instrument et les données

L'instrument est un paquet Python, `portolan`. Pour chaque source, il sonde les critères réellement pris en compte, envoie une demande sans fusionner ni reclasser, et signale tout critère perdu. Le dépôt
contient les cinquante appariements, les 2 478 issues avec leurs signes de cause, les réponses brutes et le programme d'analyse ; les tableaux se recalculent sans réseau
([description](../etape-3/donnees/LISEZMOI.md), [résultats complets](../etape-3/RESULTATS.md)).

## Ce qui manque avant toute soumission

1. **La relecture humaine.** Les appariements, les demandes, les lectures, le code et ce texte ont été produits par un assistant d'intelligence artificielle, Claude. Personne n'a encore vérifié que les cinquante œuvres sont bien
   les mêmes planches, ni que les causes lues sont justes.
2. **La lecture de Wells-Angerer (2005)**, seul travail repéré qui pourrait réduire la part de nouveauté.
3. **Les conditions de réutilisation** des notices, avant un dépôt du jeu de données dans une archive.

## Références

- Behnert, C., Lewandowski, D. (2017). Known-item searches resulting in zero hits. *Journal of Academic Librarianship*, 43(2), 128–134. https://doi.org/10.1016/j.acalib.2016.12.002
- Golub, K., Ziolkowski, P. M., Zlodi, G. (2022). Organizing subject access to cultural heritage in Swedish online museums. *Journal of Documentation*, 78(7), 211–247. https://doi.org/10.1108/JD-05-2021-0094
- Jahani, H., Azzopardi, L., Sanderson, M. (2024). Measuring the retrievability of digital library content using analytics data. *Journal of the Association for Information Science and Technology*, 75(11), 1233–1248. https://doi.org/10.1002/asi.24886
- Kimura, T., Song, Y., Batjargal, B., Kimura, F., Maeda, A. (2016). Identifying the same ukiyo-e prints from databases in Dutch and Japanese. *Digital Humanities 2016*. https://dh2016.adho.org/abstracts/409
- Singley, E. (2014). Discovery systems – testing known item searching. Billet, 18 mars 2014. https://emilysingley.net/usablelibraries/discovery-systems-testing-known-item-searching/
- Traub, M. C., Samar, T., van Ossenbruggen, J., He, J., de Vries, A., Hardman, L. (2016). Querylog-based assessment of retrievability bias in a large newspaper corpus. *JCDL 2016*. https://doi.org/10.1145/2910896.2910907
- Wells-Angerer, T. L. (2005). *A study of retrieval success with original works of art*. Mémoire de master, University of North Carolina at Chapel Hill. https://doi.org/10.17615/a627-4q26 (résumé seul consulté)
