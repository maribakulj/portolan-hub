# Étape 0 : recruter dix estampes. Règles fixées avant le tirage

**But.** Savoir si l'on peut réunir des estampes conservées à la fois à la BnF, au Rijksmuseum et au Met **sans passer par les
recherches que Portolan évaluera**, et ce que cela coûte. Arrêt prévu par la spec : moins de 10 œuvres vérifiées.

**Voies.**
- *Rijksmuseum* : moissonnage OAI-PMH de l'ensemble 260250 (« prints », 12 809 notices), qui donne les numéros de catalogue raisonné.
- *Met* : export CSV intégral. Il ne contient aucun numéro : l'œuvre y est proposée d'après l'artiste et le titre, puis confirmée par l'image.
- *BnF* : ni export ni moissonnage des estampes repéré à ce jour. On relève toutes les images fixes de l'artiste par l'index auteur, puis on
  cherche le numéro de Bartsch **localement** (zone 309). C'est une entorse : une notice sans auteur indexé échappe au relevé. Une œuvre non
  repérée est donc « non établie », jamais « absente », et le compte en est donné.

**Base de tirage.** Notices du Rijksmuseum portant un numéro de Bartsch, hors copies, d'un artiste ayant au moins 10 numéros distincts
dans l'ensemble et au moins 10 estampes au Met.

**Tirage.** Unité : le couple artiste + numéro de Bartsch (+ technique si le numéro est ambigu). Six artistes au plus, tirés au hasard
(graine 20261222), puis les numéros de chaque artiste dans un ordre aléatoire fixé par la même graine. On parcourt les artistes à tour de rôle ;
chaque candidat est examiné dans l'ordre et reçoit une issue. Deux œuvres au plus par artiste. On s'arrête à dix.

**Célèbre ou ordinaire.** Célèbre : l'œuvre a au moins un article Wikipédia. Le tirage n'est pas forcé à moitié-moitié à cette étape ; on
constate la répartition.

**Vérification.** Une œuvre est retenue si, dans chaque source, une notice décrit une épreuve de cette planche :
1. BnF et Rijksmuseum : même artiste et même numéro de Bartsch, sujet concordant, même technique, dimensions compatibles ;
2. Rijksmuseum et Met : même composition, constatée sur les images, même sens, mêmes signatures ou inscriptions quand elles sont lisibles ;
3. copies, reproductions photographiques, recueils et notices de boîte écartés.

Première lecture par Claude ; **la seconde lecture, humaine, reste due** : jusque-là les œuvres sont « proposées », pas « vérifiées ».

## Écarts

- **Après le tirage, avant toute lecture de la BnF ou du Met** : « anonymous » figurait parmi les artistes éligibles et avait été tiré. Ce n'est
  pas un artiste, et ses numéros renvoient à des volumes différents. Il est écarté et remplacé par un artiste tiré à la suite, même graine. Les
  cinq autres artistes et l'ordre de leurs numéros sont inchangés.
- **Après le premier tirage** : cinq des six artistes tirés n'ont presque aucune notice par planche au catalogue de la BnF (leurs estampes y sont
  décrites par recueils). Le premier tirage ne peut donc pas donner dix œuvres. Son résultat est conservé et publié tel quel. **Second tirage**,
  règle fixée avant de lire les notices BnF des artistes restants : on recense les douze artistes éligibles ; on garde ceux dont la BnF décrit
  individuellement au moins 10 numéros de Bartsch ; on reprend le tour de rôle, même graine, numéros mélangés par artiste, en complétant jusqu'à
  dix œuvres sans limite par artiste. Ce second lot ne représente que les artistes catalogués à la pièce par la BnF.
