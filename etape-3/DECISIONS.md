# Décisions prises en autonomie

Le 22 décembre 2026, il a été demandé à Claude de ne plus poser de question et de trancher lui-même. Chaque décision est notée ici avec sa raison ;
toutes peuvent être reprises.

| n° | décision | raison |
|---|---|---|
| 1 | Les trois sources restent BnF, Rijksmuseum, Met. | Aucune n'a échoué à l'étape 1 ni au pilote. |
| 2 | Les œuvres prises dans des recueils sans notice propre restent hors de l'expérience. | Recommandation de la spec ; cette barrière se compte à part. |
| 3 | « Vocabulaire » reste une cause de recherche dans H2, et le résultat est donné **aussi** en le comptant comme description. | Le choix aide H2 : il ne doit pas être invisible. |
| 4 | Les dix œuvres du pilote sont **exclues** de la mesure. Les 50 œuvres sont nouvelles. | La suite de causes a été ajustée sur elles. |
| 5 | 20 œuvres recrutées par Bartsch (voie A), 30 sans numéro (voie B), 4 au plus par artiste en voie B. | La voie B porte la comparaison ; la voie A garde un lien avec le pilote. |
| 6 | Sujets dans les trois langues : libellés de Wikidata pour l'entité représentée. | Une seule autorité, extérieure aux trois sources, pour les trois langues. |
| 7 | Titres : anglais selon l'Art Institute of Chicago ; français et néerlandais **traduits à l'aveugle** du titre anglais par un traducteur qui n'a accès ni aux notices ni aux hypothèses. | Aucune autorité néerlandaise de titres n'a répondu : Boijmans et Teylers bloquent les robots, le RKD n'offre pas d'API ouverte, Leyde ne répond pas. Le même procédé pour les deux langues évite d'en avantager une. |
| 8 | Numéro de catalogue : le premier que donne l'Art Institute of Chicago, cherché après le recrutement. | Extérieur aux trois sources, et disponible pour les artistes de la voie B. |
| 9 | La seconde lecture humaine n'aura pas lieu avant la mesure. Tout résultat est donc **provisoire** et le dit. | Personne d'autre n'est disponible dans cette boucle ; Claude ne peut pas se relire lui-même et l'appeler une seconde lecture. |

## Changements, avant tout envoi de demande

| n° | décision | raison |
|---|---|---|
| 6 *bis* | Les sujets français et néerlandais viennent du même traducteur aveugle que les titres, plus de Wikidata. | Ses libellés ne sont pas des mots de recherche : « persoon uit de boerenstand » pour *paysan*, « mendiant ou mendiante ». |
| 7 *bis* | Le traducteur donne le titre usuel s'il en connaît un, et le signale. | Traduire mot à mot « The Philosophers' Retreat » quand l'estampe s'appelle *Le Repos des philosophes* ne ressemblerait à aucune demande réelle. |
| 8 *bis* | En voie B, le numéro est celui du catalogue que Chicago cite le plus souvent pour l'artiste. L'ancienne règle reste mesurée à part (« spécialiste-premier »). | Le premier numéro est parfois celui d'un catalogue de marchand (« Roullier »). Règle changée après lecture des notices, donc les deux sont publiées. |
| 10 | *Melchior* de Bellange est écarté. *Carnot malade* et *Les Vieux Messieurs* de Toulouse-Lautrec complètent la voie B. | Ses deux notices à la BnF contredisent chacune un numéro du Rijksmuseum ; la règle de recrutement tranche. |
| 11 | *Le Petit Savoyard* de Boucher est écarté, et le relevé BnF de Boucher arrêté. | L'épreuve du Met est une copie inversée : aucune œuvre de Boucher ne remplit les conditions, quoi que contienne la BnF. |
| 12 | Une œuvre reste si une notice BnF au moins ne contredit aucun numéro ; ses autres notices restent des cibles. | *Gaspard* : la série de la BnF permute les numéros des trois rois. |
| 13 | Pas d'analyse par célébrité. | 3 œuvres sur 50 ont un article Wikipédia (Dürer B. 77, 78 et 85), 4 si *Italian Souvenir* est bien Corot D. 5. |
| 14 | La lecture *vocabulaire* / *description* est faite par deux lecteurs séparés ; un désaccord compte contre H2. | Une seule lecture par celui qui a écrit l'hypothèse ne vaudrait rien. Ce sont deux instances d'un modèle, pas deux personnes. |

## Pendant la mesure, avant lecture d'un résultat

| n° | décision | raison |
|---|---|---|
| 15 | Le Met est interrogé toutes les 2 s au lieu de 0,2 s, et un refus (403) arrête la source. Les demandes refusées sont reposées ; elles ne comptent pas comme échecs. | Son site a bloqué à la 41ᵉ œuvre. On ralentit, on ne contourne pas. |
| 16 | Après la mesure, toutes les recherches revenues vides et 40 recherches pleines par source sont reposées une fois (`stabilite.py`). Le résultat est publié, les réponses d'origine restent celles de la mesure. | Le Met a répondu une fois « objet introuvable » pour une estampe qu'il servait une minute plus tard : un faux « 0 résultat » passager serait invisible. |
| 17 | La consigne des lecteurs dit : si un seul des mots absents n'a aucun équivalent dans la notice, répondre « description ». Chaque lecteur lit toutes les fiches, l'autre ordre pour l'un des deux. | Écrite avant tout tableau de résultats, et du côté qui joue contre H2. Le nom de la source n'est pas donné, mais une notice peut la trahir. |

## Après lecture des résultats

| n° | décision | raison |
|---|---|---|
| 18 | H1 reste **indécise**, bien que deux calculs faits après coup aillent dans son sens. | La règle était fixée d'avance ; la changer maintenant reviendrait à choisir le verdict. |
| 19 | Une liste coupée ne prouve plus une absence dans les contrôles du Met. | Elle créait 39 faux signes « période ». Aucune issue ni cause ne change. |
| 20 | Les demandes sur Corot et Manet sont reposées avec la forme du nom qu'écrit le Rijksmuseum, à part des résultats (`noms.py`). | Le choix de Wikidata expliquait 8 des 9 échecs du musée pour l'usage programme : il fallait le dire et le chiffrer. |
| 21 | L'article est une version de travail, qui dit avoir été produite par un assistant et n'avoir été relue par personne. | C'est vrai, et cela change ce qu'on peut en faire. |
| 22 | Les conclusions sont réécrites après une relecture adverse par une instance séparée. L'usage n'est plus dit plus lourd que l'institution, la portée de H2 est bornée aux œuvres décrites à la pièce, et les absences fausses sont données par langue. | Elle a recalculé les chiffres, tous justes, et montré que trois phrases en disaient plus qu'eux. |
| 23 | Consigné après coup : à 15 h 17 UTC, une minute après les premiers envois, la règle qui lit la langue des titres du Rijksmuseum a été changée pour compter tous les titres, pas seulement le préféré. | Correction faite sans regarder de résultat. Elle ne modifie aucun signe de langue. |
