# Étape 3 : tableaux

Produit par `bilan.py`. Entre crochets, intervalle à 95 % par rééchantillonnage des œuvres.

2478 demandes jugées, 0 indéterminées.

### Trouvées à 10, demande naïve, langue de la source

| usage | bnf | rijksmuseum | met |
|---|---|---|---|
| grand public | 78 % [66–90] | 0 % [0–0] | 84 % [74–94] |
| spécialiste (voie B) | 57 % [40–73] | 0 % [0–0] | 0 % [0–0] |
| historien de l'art | 24 % [14–36] | 0 % [0–0] | 14 % [6–24] |
| programme (liste entière) | 100 % [100–100] | 0 % [0–0] | 4 % [0–10] |

### Trouvées à 50, demande naïve, langue de la source

| usage | bnf | rijksmuseum | met |
|---|---|---|---|
| grand public | 78 % [66–90] | 0 % [0–0] | 86 % [76–94] |
| spécialiste (voie B) | 77 % [60–90] | 0 % [0–0] | 0 % [0–0] |
| historien de l'art | 42 % [28–56] | 0 % [0–0] | 18 % [8–28] |
| programme (liste entière) | 100 % [100–100] | 0 % [0–0] | 4 % [0–10] |

### Trouvées à 10, demande naïve, langues étrangères

| usage | bnf | rijksmuseum | met |
|---|---|---|---|
| grand public | 13 % [6–22] | 0 % [0–0] | 24 % [16–33] |
| historien de l'art | 2 % [0–5] | 0 % [0–0] | 2 % [0–6] |

### Trouvées à 10, demande traduite, langue de la source

| usage | bnf | rijksmuseum | met |
|---|---|---|---|
| grand public | 72 % [60–84] | 18 % [8–28] | 84 % [74–94] |
| spécialiste (voie B) | 63 % [47–80] | 0 % [0–0] | 0 % [0–0] |
| historien de l'art | 28 % [16–40] | 12 % [4–22] | 14 % [6–22] |
| programme (liste entière) | 82 % [72–92] | 82 % [72–92] | 92 % [84–98] |

### Trouvées à 50, demande traduite, langue de la source

| usage | bnf | rijksmuseum | met |
|---|---|---|---|
| grand public | 72 % [60–84] | 18 % [8–28] | 86 % [76–94] |
| spécialiste (voie B) | 73 % [57–87] | 37 % [20–53] | 10 % [0–23] |
| historien de l'art | 30 % [18–44] | 16 % [6–26] | 20 % [10–30] |
| programme (liste entière) | 82 % [72–92] | 82 % [72–92] | 92 % [84–98] |

### Trouvées à 10, demande traduite, langues étrangères

| usage | bnf | rijksmuseum | met |
|---|---|---|---|
| grand public | 12 % [5–20] | 2 % [0–5] | 24 % [16–33] |
| historien de l'art | 13 % [5–22] | 10 % [2–18] | 8 % [2–15] |

### Trouvées à 10 par formulation et par voie (naïve → traduite)

| formulation | voie | bnf | rijksmuseum | met |
|---|---|---|---|---|
| public-fr | A | 80 % → 65 % | 0 % → 0 % | 15 % → 15 % |
| public-fr | B | 77 % → 77 % | 0 % → 3 % | 53 % → 53 % |
| public-en | A | 15 % → 15 % | 0 % → 5 % | 95 % → 95 % |
| public-en | B | 23 % → 23 % | 0 % → 0 % | 77 % → 77 % |
| public-nl | A | 10 % → 5 % | 0 % → 40 % | 10 % → 10 % |
| public-nl | B | 3 % → 3 % | 0 % → 3 % | 10 % → 10 % |
| specialiste | A | 85 % → 75 % | 0 % → 0 % | 0 % → 0 % |
| specialiste | B | 57 % → 63 % | 0 % → 0 % | 0 % → 0 % |
| histoire-fr | A | 30 % → 35 % | 0 % → 0 % | 0 % → 20 % |
| histoire-fr | B | 20 % → 23 % | 0 % → 17 % | 3 % → 7 % |
| histoire-en | A | 0 % → 25 % | 0 % → 0 % | 20 % → 35 % |
| histoire-en | B | 0 % → 10 % | 0 % → 17 % | 10 % → 0 % |
| histoire-nl | A | 0 % → 15 % | 0 % → 5 % | 0 % → 10 % |
| histoire-nl | B | 7 % → 7 % | 0 % → 17 % | 3 % → 0 % |
| programme | A | 100 % → 65 % | 0 % → 100 % | 0 % → 100 % |
| programme | B | 100 % → 93 % | 0 % → 70 % | 7 % → 87 % |
| specialiste-premier | B | 62 % → 62 % | 0 % → 0 % | 0 % → 0 % |

### Grand public traduit, langue de la source : titre usuel ou traduit

| source | usuel | traduit |
|---|---|---|
| bnf | 89 % [78–97] | 29 % [7–55] |
| rijksmuseum | 45 % [15–75] | 10 % [2–20] |

### H1 : écarts entre sources, par usage (points)

| usage | bnf − rijksmuseum | bnf − met | rijksmuseum − met |
|---|---|---|---|
| grand public | +54 [+38 ; +70] | -12 [-28 ; +4] | -66 [-80 ; -50] |
| spécialiste (voie B) | +63 [+47 ; +80] | +63 [+47 ; +80] | +0 [+0 ; +0] |
| historien de l'art | +16 [+0 ; +32] | +14 [+2 ; +26] | -2 [-14 ; +10] |
| programme (liste entière) | +0 [-12 ; +12] | -10 [-22 ; +2] | -10 [-18 ; -2] |

**H1 : indécise.** Renversements nets : aucun.

### D'où vient la variation des taux

| tableau | institution | usage | rencontre |
|---|---|---|---|
| 3 sources × 4 usages, langue de la source | 15 % [10–23] | 63 % [53–72] | 21 % [14–30] |
| 3 sources × 8 formulations | 8 % [4–12] | 59 % [52–65] | 33 % [27–41] |

### Causes des échecs, demande naïve

| source | critère | langue | vocabulaire | description | indexation | classement | sans cause | échecs |
|---|---|---|---|---|---|---|---|---|
| bnf | 0 | 174 | 23 | 7 | 3 | 43 | 0 | 250 |
| rijksmuseum | 400 | 0 | 0 | 0 | 0 | 0 | 0 | 400 |
| met | 0 | 222 | 49 | 51 | 0 | 1 | 0 | 323 |
| ensemble | 400 | 396 | 72 | 58 | 3 | 44 | 0 | 973 |

### Causes des échecs, demande traduite

| source | critère | langue | vocabulaire | description | indexation | classement | sans cause | échecs |
|---|---|---|---|---|---|---|---|---|
| bnf | 0 | 157 | 20 | 7 | 55 | 11 | 0 | 250 |
| rijksmuseum | 42 | 144 | 51 | 6 | 71 | 18 | 0 | 332 |
| met | 46 | 137 | 22 | 1 | 60 | 7 | 0 | 273 |
| ensemble | 88 | 438 | 93 | 14 | 186 | 36 | 0 | 855 |

Sans cause : 0 sur 1828, soit 0 %. Arrêt au-delà de 20 %.
Échecs portant au moins deux signes : 752 sur 1828.

### H2 : part de la description dans les échecs

| calcul | part | échecs |
|---|---|---|
| **principal** : traduites, trois langues | 2 % [1–3] | 855 |
| vocabulaire compté comme description | 13 % [10–15] | 855 |
| langue de la source seulement | 4 % [2–7] | 324 |
| langue de la source, vocabulaire compris | 31 % [24–38] | 324 |
| voie A | 0 % [0–0] | 333 |
| voie B | 3 % [1–4] | 522 |
| demandes naïves | 6 % [5–7] | 973 |

**H2 : soutenue.**

### Fausses absences d'une fédération naïve (0 résultat pour une œuvre conservée)

| source | langue de la source | langues étrangères | ensemble |
|---|---|---|---|
| bnf | 6 % [3–9] | 74 % [67–82] | 40 % [36–44] |
| rijksmuseum | 97 % [94–99] | 98 % [96–100] | 98 % [96–99] |
| met | 26 % [20–31] | 56 % [48–62] | 40 % [36–46] |
| ensemble | 43 % [40–45] | 76 % [72–80] | 60 % [57–62] |

### Issues

| source | version | trouvée | enfouie | introuvable | indemandable |
|---|---|---|---|---|---|
| bnf | naïve | 103 | 95 | 202 | 0 |
| bnf | traduite | 114 | 48 | 238 | 0 |
| rijksmuseum | naïve | 0 | 0 | 400 | 0 |
| rijksmuseum | traduite | 31 | 55 | 264 | 50 |
| met | naïve | 75 | 32 | 293 | 0 |
| met | traduite | 83 | 61 | 206 | 50 |

Listes rangées par identifiant, jugées sur leur longueur : 244 (bnf 0, rijksmuseum 156, met 88).

## Hors protocole

Calculs ajoutés après avoir vu les tableaux précédents. Ils éclairent, ils ne tranchent rien.

### Causes par usage, demande traduite, langue de la source

| usage | critère | langue | vocabulaire | description | indexation | classement | échecs |
|---|---|---|---|---|---|---|---|
| grand public | 0 | 0 | 38 | 8 | 16 | 1 | 63 |
| spécialiste (voie B) | 88 | 0 | 10 | 6 | 4 | 8 | 116 |
| historien de l'art | 0 | 0 | 31 | 0 | 74 | 18 | 123 |
| programme (liste entière) | 0 | 0 | 8 | 0 | 14 | 0 | 22 |

### H2 si les numéros absents du Met comptent comme description

| échecs | description | avec le vocabulaire | nombre |
|---|---|---|---|
| traduites, trois langues | 7 % [7–8] | 18 % [15–20] | 855 |
| traduites, langue de la source | 20 % [17–23] | 45 % [39–51] | 324 |
| naïves, langue de la source | 14 % [13–15] | 31 % [29–34] | 414 |

### Un même lecteur, une même langue : voie B, demande traduite

| formulation | bnf | rijksmuseum | met | bnf − met |
|---|---|---|---|---|
| public-fr | 77 % | 3 % | 53 % | +23 [+7 ; +40] |
| public-en | 23 % | 0 % | 77 % | -53 [-70 ; -37] |
| public-nl | 3 % | 3 % | 10 % | -7 [-17 ; +0] |
| specialiste | 63 % | 0 % | 0 % | +63 [+47 ; +80] |

### Échecs d'indexation, demande traduite : critère muet

| source | usage | critère | échecs |
|---|---|---|---|
| met | histoire | sujet | 60 |
| rijksmuseum | histoire | sujet | 32 |
| bnf | histoire | sujet | 28 |
| rijksmuseum | public | titre | 23 |
| bnf | histoire | periode | 10 |
| bnf | programme | periode | 9 |
| bnf | public | titre | 6 |
| rijksmuseum | specialiste | artiste | 4 |
| rijksmuseum | programme | artiste | 4 |
| rijksmuseum | public | artiste+titre | 4 |
| rijksmuseum | public | artiste | 3 |
| bnf | histoire | periode+sujet | 2 |
| rijksmuseum | programme | type | 1 |

### Une demande, trois institutions qui conservent l'œuvre : combien la rendent

| formulation | version | œuvres | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|---|
| public-fr | naïve | 50 | 20 % | 44 % | 36 % | 0 % |
| public-fr | traduite | 50 | 26 % | 38 % | 34 % | 2 % |
| public-en | naïve | 50 | 14 % | 68 % | 18 % | 0 % |
| public-en | traduite | 50 | 14 % | 68 % | 16 % | 2 % |
| public-nl | naïve | 50 | 88 % | 8 % | 4 % | 0 % |
| public-nl | traduite | 50 | 74 % | 22 % | 2 % | 2 % |
| specialiste | naïve | 30 | 43 % | 57 % | 0 % | 0 % |
| specialiste | traduite | 30 | 37 % | 63 % | 0 % | 0 % |
| histoire-fr | naïve | 50 | 76 % | 22 % | 2 % | 0 % |
| histoire-fr | traduite | 50 | 56 % | 38 % | 6 % | 0 % |
| histoire-en | naïve | 50 | 86 % | 14 % | 0 % | 0 % |
| histoire-en | traduite | 50 | 66 % | 28 % | 6 % | 0 % |
| histoire-nl | naïve | 50 | 96 % | 2 % | 2 % | 0 % |
| histoire-nl | traduite | 50 | 76 % | 22 % | 2 % | 0 % |
| programme | naïve | 50 | 0 % | 96 % | 4 % | 0 % |
| programme | traduite | 50 | 0 % | 12 % | 20 % | 68 % |

### La décomposition tient-elle sans l'usage programme

| tableau | institution | usage | rencontre | usage devant |
|---|---|---|---|---|
| trois usages, sans le programme | 36 % [25–48] | 36 % [25–48] | 28 % [18–40] | 50 % |
| quatre usages, programme jugé à 10 comme les autres | 24 % [16–33] | 45 % [36–55] | 31 % [21–43] | 100 % |

### H1 si Corot et Manet étaient nommés comme au Rijksmuseum

| usage | bnf | rijksmuseum | met | bnf − rijksmuseum | bnf − met | rijksmuseum − met |
|---|---|---|---|---|---|---|
| grand public | 72 % | 24 % | 88 % | +48 [+32 ; +64] | -16 [-32 ; +0] | -64 [-78 ; -48] |
| spécialiste (voie B) | 63 % | 0 % | 0 % | +63 [+47 ; +80] | +63 [+47 ; +80] | +0 [+0 ; +0] |
| historien de l'art | 28 % | 12 % | 14 % | +16 [+0 ; +32] | +14 [+2 ; +26] | -2 [-14 ; +10] |
| programme (liste entière) | 82 % | 98 % | 100 % | -16 [-26 ; -6] | -18 [-28 ; -8] | -2 [-6 ; +0] |

Renversements nets avec ces noms : bnf devant rijksmuseum pour « public », derrière pour « programme » ; bnf devant rijksmuseum pour « specialiste », derrière pour « programme » ; bnf devant met pour « specialiste », derrière pour « programme » ; bnf devant met pour « histoire », derrière pour « programme ».
