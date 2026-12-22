# Étape 3 : résultats de la mesure

22 décembre 2026. Cinquante estampes conservées à la BnF, au Rijksmuseum et au Met ; 2 478 demandes, toutes jugées, aucune indéterminée. Le [protocole](PROTOCOLE.md) a été
versé avant l'envoi, l'analyse avant la lecture des résultats. Tous les tableaux : [donnees/bilan.md](donnees/bilan.md). Le jeu de données : [donnees/LISEZMOI.md](donnees/LISEZMOI.md).

**Provisoire : personne n'a relu les appariements, ni les lectures d'échecs.**

## Ce que le protocole permet de dire

Œuvres trouvées, demande traduite pour chaque source et posée dans sa langue. Entre crochets, l'intervalle à 95 %.

| usage | BnF | Rijksmuseum | Met |
|---|---|---|---|
| grand public | 72 % [60–84] | 18 % [8–28] | 84 % [74–94] |
| spécialiste (30 œuvres recrutées sans numéro) | 63 % [47–80] | 0 % | 0 % |
| historien de l'art | 28 % [16–40] | 12 % [4–22] | 14 % [6–22] |
| programme (dans la liste entière) | 82 % [72–92] | 82 % [72–92] | 92 % [84–98] |

**H1, l'ordre des institutions change selon l'usage : indécise.** L'ordre observé change : le Met passe devant la BnF pour le grand public et le programme, derrière pour le
spécialiste et l'historien. Mais la règle exigeait deux écarts nets de sens contraire, et l'avance du Met sur la BnF ne l'est pas : 12 points pour le grand public
[−4 ; 28], 10 pour le programme [−2 ; 22].

**H2, la description n'explique pas la majorité des échecs : soutenue.** Elle en explique 2 % [1–3] sur 855, et 13 % [10–15] si l'on y ajoute le vocabulaire. Dans la seule langue de
la source, 4 % et 31 %. Aucun échec n'est resté sans cause.

**La question elle-même.** Entre les douze cases du tableau, l'usage porte 63 % de la variation [53–72], la rencontre de l'usage et de l'institution 21 % [14–30],
l'institution seule 15 % [10–23]. **L'avance de l'usage tient au seul usage programme**, voir plus bas ; la part de la rencontre, elle, résiste.

**Fausses absences.** Une fédération qui envoie le même texte partout lit « 0 résultat » pour une œuvre conservée 714 fois sur 1 200 (60 %). Le Rijksmuseum y pèse
lourd : son API n'a pas de champ de texte libre, et la demande y part dans le filtre de titre (391 sur 400). À la BnF et au Met, la part est de 40 % chacun, mais la
langue change tout : 6 % et 26 % dans la leur, 74 % et 56 % dans une autre.

## Les causes

Échecs des demandes traduites :

| source | critère | langue | vocabulaire | description | indexation | classement | échecs |
|---|---|---|---|---|---|---|---|
| BnF | 0 | 157 | 20 | 7 | 55 | 11 | 250 |
| Rijksmuseum | 42 | 144 | 51 | 6 | 71 | 18 | 332 |
| Met | 46 | 137 | 22 | 1 | 60 | 7 | 273 |

- **La langue** cause un échec sur deux (438 sur 855). Cette part dépend du plan : 531 échecs viennent de demandes en langue étrangère, où un mot absent est presque toujours compté comme langue.
- **L'indexation** vient ensuite : l'information est dans la notice, mais pas dans le champ que la demande atteint. 122 de ces 186 échecs viennent du sujet : ce que dit le titre
  n'est pas repris dans l'index des sujets.
- **Le Rijksmuseum affiche plusieurs titres par notice et n'en cherche qu'un.** « Le repos des philosophes », second titre d'une estampe de Corot, ne rend rien ;
  « Filosofen of mannen bij een groep bomen », titre principal de la même notice, la rend. Vérifié sur quelques titres, hors mesure ;
  réponses dans l'archive, `verif/`.
- **Le numéro de catalogue** ne sert qu'à la BnF. Le Rijksmuseum l'écrit dans ses notices sans permettre de le chercher ; le Met ne le publie pas.

## Hors protocole

Calculé après avoir vu les tableaux. Cela éclaire, cela ne tranche rien.

1. **À langue constante, l'ordre s'inverse nettement.** Sur les 30 mêmes œuvres : par le titre anglais, le Met en trouve 77 % et la BnF 23 % (écart 53 points [37–70]) ;
   par l'artiste et le numéro, la BnF 63 % et le Met aucune (63 [47–80]). La règle de H1 ne regardait pas cette comparaison.
2. **La forme du nom compte autant que le reste.** Les noms venaient de Wikidata : « Jean-Baptiste Camille Corot », « Édouard Manet ». La BnF accepte les variantes. Le
   Rijksmuseum écrit « Camille Corot » et « Edouard Manet » et cherche à la lettre : les huit œuvres de ces deux artistes y échappent à l'usage programme et au
   grand public néerlandais. Avec la forme du musée, l'usage programme passe au Rijksmuseum de 82 à 98 %, au Met de 92 à 100 % ; la BnF reste à 82 %. Les renversements exigés par H1
   deviennent alors nets, contre l'usage programme. **Ce n'est pas le résultat enregistré** : il montre à quoi tient l'indécision.
3. **Les numéros absents du Met.** Comptés comme silence de la description plutôt que comme critère manquant, ils portent sa part à 7 % des échecs, et à 20 % dans la langue
   de la source ; avec le vocabulaire, 45 % [39–51]. H2 tient dans tous les cas, mais dans ce dernier l'intervalle touche la moitié.
4. **Une même demande atteint rarement les trois.** Par le titre et l'artiste, dans une langue donnée, au plus 2 % des œuvres sortent des trois institutions à la fois, contre 68 %
   pour l'usage programme, qui se passe de langue.

5. **Sans l'usage programme, l'usage ne pèse plus davantage que l'institution** : 36 % chacun [25–48], et 28 % pour leur rencontre [18–40]. Si on le garde en le jugeant à 10 résultats
   comme les autres : institution 24 %, usage 45 %, rencontre 31 %.

## Ce que ces chiffres ne disent pas

- **H2 vaut pour des œuvres décrites à la pièce.** Le recrutement exigeait une notice propre et un sujet concordant dans chaque source. Les estampes que la BnF décrit par boîtes ou recueils,
  cas fréquent à l'étape 0, sont donc exclues d'avance, et avec elles les notices les plus muettes.
- **L'anglais part avec un avantage** : ses titres viennent d'un musée, les autres d'un traducteur automatique. Dix-huit sur cinquante sont identiques à un titre du Met.

- **L'usage programme réussit à bon compte.** Il lui suffit que l'œuvre soit dans la liste, dont la longueur médiane va de 85 à 109 notices.
- **La cause retenue dépend de l'ordre des contrôles** : les échecs qui portent plusieurs signes sont nombreux (752 sur 1 828, naïves comprises). Tous les signes sont dans `issues.json`.
- **« Aucun échec sans cause » est un critère facile** : le lecteur doit choisir entre deux réponses, il ne peut pas dire « je ne sais pas ».
- **Les deux lecteurs sont d'accord 284 fois sur 284.** Ce sont deux instances du même modèle : l'accord dit que la lecture se répète, pas qu'elle est juste. Elle penche parfois
  vers *vocabulaire* : une estampe demandée avec « une quenouille et un ange », dont la notice dit *La Vierge au fuseau*, y est classée alors que l'ange n'y est pas. Certaines notices
  trahissent aussi leur source.
- **L'avantage de la BnF sur le Rijksmuseum pour le grand public tient en partie au traducteur**, qui connaissait 36 titres usuels en français et 11 en néerlandais. Pour les
  seuls titres traduits mot à mot, la BnF tombe à 29 % [7–55] et le Rijksmuseum à 10 % [2–20].
- Les taux décrivent des API un jour donné, pas les sites que voit le public, ni des demandes de personnes réelles.

## Déroulement

- Le Met a refusé des requêtes à la 41ᵉ œuvre. La mesure s'est arrêtée, puis a repris à une requête toutes les 2 s. Rien n'a été contourné.
- Toutes les recherches vides ont été reposées le même jour, plus 40 pleines par source : 436 à la BnF, 349 au Met, 674 au Rijksmuseum. **Aucun des 1 459 totaux n'a changé** ; une seule liste,
  au Met, a changé d'ordre ou de contenu. Les zéros ne sont pas des accidents passagers. À la BnF, 85 de ces demandes, restées d'abord sans réponse, ont dû être renvoyées.
- Un signe de cause était faux après la première exécution : une liste du Met coupée à 10 000 notices passait pour une absence. Corrigé et rejoué : 39 signes « période »
  retirés, aucune issue ni aucune cause changée, pilote identique.
