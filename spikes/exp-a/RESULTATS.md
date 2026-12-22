# Test court d'EXP-A : résultats

Capture du 22 décembre 2026. 30 notices (75 couples notice-agent), plus une réplication exploratoire sur 299 notices.
Protocole : [PROTOCOLE.md](PROTOCOLE.md), commité avant la mesure.

## Décisions conservées par rapport à A0 (INTERMARC)

| | décisions tranchées dans A0 | V1, DC de la BnF | V2, INTERMARC → DC Palomar | V3, DC BnF → MODS Palomar |
|---|---:|---:|---:|---:|
| Q1 graveur, règle E | 40 | 0 | 0 | 0 |
| Q1 graveur, règle L | 40 | 39 | 0 | 39 |
| Q2 créateur, règle E | 60 | 41 | 25 | 0 |
| Q2 créateur, règle L | 60 | 60 | 25 | 60 |
| Q3 avant 1800, règle E | 29 | 0 | 0 | 29 |
| Q3 avant 1800, règle L | 29 | 29 | 29 | 29 |

E : rôle ou type de date porté par un élément dédié. L : E, plus le libellé en fin de chaîne et `dc:date` lue comme publication.

Réplication, V1 sous L : Q1 165 appuis conservés sur 165 ; Q3 208 décisions conservées sur 208.

## Lecture

1. **La règle d'admissibilité pèse plus que la transformation.** Le même Dublin Core conserve 0 ou 39 graveurs sur 40 selon que
   l'on accepte ou non le libellé. Les zéros de E sur Q1 découlent du schéma : ils ne sont pas une découverte.
2. **H1 n'est pas appuyée pour le Dublin Core de la BnF** si l'on lit les libellés : presque rien ne se perd, ici comme dans la réplication.
3. **Quand la perte est réelle (V2, Q1), le rapport de Palomar l'annonce déjà**, 40 fois sur 40. La répondabilité n'ajoute rien.
4. **Un écart résiste : V2, Q2.** Les deux concurrents annoncent « perdu » pour 25 décisions sur 60 qui sont en fait conservées
   (16 sur 47 sans Bonneville). Une question grossière survit à une perte fine. C'est cependant un seul mécanisme, la vedette
   principale 100 devenue `dc:creator`, et non 25 observations indépendantes.
5. **En V3, le rapport et le diff se contredisent**, et la règle décide lequel a raison : sous L le diff, sous E le rapport.
6. **Les 60 audits de Palomar rendent `:faithful`**, même quand tous les graveurs ont disparu : toute perte y est « signalée ». Le
   verdict global ne dit pas si une question reste posable.

## Relecture des cas isolés

| notice | écart | cause |
|---|---|---|
| cb352858296 | Hugnet, graveur en INTERMARC, ne l'est plus en DC | Le rôle porte sur un exemplaire (`$5` RES 8-Z DON-609). Différence de granularité, pas perte fautive |
| cb40251176m | « ca 1798 » devient 1798 | Incertitude perdue, non signalée. L'écart d'état dépend du choix de lire « ca » à ± 5 ans |
| cb467130771, cb46987963k | date présente en DC, absente de 260 $d | Le DC vient de la zone 008, que ce lecteur A0 ignore |
| cb32176775j | date indéterminée en A0 | Défaut du lecteur : 260 $d contient aussi « D. L. 1555 » |
| cb41605498h | Wurster, Randegger & Co. graveur en DC seulement | Absent des zones d'agent de l'INTERMARC diffusé. Non expliqué |

## Critère et verdict

Le critère est franchi à la lettre (V2, Q2 : 25/60, soit 42 %, non dû à la seule règle E). Il l'est faiblement, par un seul mécanisme.
Le test ne justifie pas la plateforme décrite dans la spec. Il justifie une question plus étroite : **la répondabilité est une
propriété du couple (représentation, règle d'admissibilité)**, et l'expérience doit croiser les deux.

## Limites

- Échantillon petit, riche en rôles, ordonné par le moteur de la BnF ; François Bonneville apparaît dans 13 des 20 estampes.
- Les deux règles sont les miennes ; aucune annotation humaine. A0 n'est pas la vérité, ni même un sur-ensemble du DC.
- Écart au protocole : « ca » lu à ± 5 ans, choix fait pendant l'écriture du script. La réplication a été décidée après la mesure.
- Q3 n'a qu'une source de réfutation, la clôture « une seule date ». Aucune preuve négative explicite sur les rôles n'a été rencontrée.
- Le rapport de Palomar est comparé au niveau du champ (`f700_4`) ; il ne nomme pas l'occurrence.

## Rejouer

Hors ligne, bibliothèque standard de Python : `python3 mesure.py` puis `python3 replication.py`.
Avec réseau : `dev_roles.py`, `collecte.py`, `replication.py collecte`. `palomar.clj` a tourné sur Palomar `41ca536`.
Données : catalogue général de la BnF, via son API SRU.
