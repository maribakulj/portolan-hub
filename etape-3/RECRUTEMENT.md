# Étape 3 : recrutement des 50 œuvres. Règles fixées avant de lire les listes

**Voie A, 20 œuvres, par numéro de Bartsch.** Suite du second tirage de l'étape 0 (Dürer, Raimondi, Schongauer, même graine, même ordre), en sautant
les œuvres du pilote. Mêmes conditions qu'à l'étape 0.

**Voie B, 30 œuvres, sans aucun numéro de catalogue.** Artistes éligibles : au moins 10 notices dans l'ensemble 260250 du Rijksmuseum, dont moins
d'une sur dix avec un numéro de Bartsch ; au moins 10 estampes au Met ; au moins 30 notices d'estampes à la pièce à la BnF. Ils sont 23. On les
parcourt dans un ordre tiré au hasard (graine 20261223). Pour chacun, les notices du Rijksmuseum sont prises dans un ordre aléatoire de même
graine. Une œuvre est retenue si l'on trouve la même planche au Met et à la BnF. On s'arrête à 4 œuvres par artiste, à 40 notices examinées, et à 30
œuvres en tout.

**Ce qui rapproche deux notices en voie B** : artiste, sujet du titre, date et dimensions. Les numéros de catalogue ne servent pas à trouver
l'œuvre ; s'ils se contredisent ensuite, l'œuvre est écartée.

**Conditions communes.**
1. Rijksmuseum et Met : même planche, constatée sur les images (composition, sens, inscriptions).
2. BnF : sujet concordant, technique concordante, dimensions compatibles à 1 cm près (planche contre feuille tolérée si c'est dit).
3. L'Art Institute of Chicago a la même planche, pour le titre anglais et le numéro.
4. Copies, reproductions, recueils et notices de série entière écartés.

La condition 3 favorise les œuvres largement conservées : c'est une limite de portée, pas un biais entre les trois sources.

**Célébrité.** Une œuvre est « célèbre » si elle a un article Wikipédia dans une langue quelconque, d'après Wikidata. La répartition est constatée,
pas forcée.

## Résultat

Cinquante œuvres : `donnees/oeuvres.json`. Voie A : 8 Dürer, 4 Raimondi, 8 Schongauer. Voie B : Corot 4, Bracquemond 1, Callot 4, Millet 4, Manet 4,
Fragonard 4, Degas 4, Bellange 3, Toulouse-Lautrec 2. Boucher, Denis, Bonnet, Robert et Bosse n'ont donné aucune œuvre remplissant les conditions ;
Nanteuil et les suivants n'ont pas été atteints.

Chaque œuvre a au moins une paire Rijksmuseum-Met contrôlée sur les images. Deux erreurs ont été rattrapées ainsi : une planche de *Misères de la
guerre* prise pour une autre, et une copie inversée du *Petit Savoyard*. Chicago bloque ses images aux programmes : sa notice est rapprochée par le
titre, le numéro et les dimensions seulement. Une partie des épreuves supplémentaires du Met, dont cinq sans image publiée, est retenue sur le titre, l'état et les dimensions.

**Le repérage s'est fait par les mots des titres** : une œuvre dont les titres ne se ressemblent pas d'une source à l'autre a pu échapper. Ce biais
favorise les œuvres trouvables. Une œuvre d'abord manquée (*Les Vieux Messieurs*) a été retrouvée en relisant la liste dans l'ordre.

**Personne d'autre que Claude n'a relu ces appariements.**
