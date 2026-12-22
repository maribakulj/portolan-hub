# Étape 2 : protocole du pilote

Écrit et versé le 22 décembre 2026, avant l'envoi des demandes. Dix œuvres, trois sources, quatre usages. Le pilote ne mesure rien de
général : il éprouve la suite de contrôles. **On révise la méthode si plus d'un échec sur cinq reste sans cause.**

## Les demandes

Tous les mots viennent d'autorités extérieures aux trois sources ; ils sont dans `demandes.json`, avec leur origine.

- **Titre français** : Bartsch, *Le peintre graveur* (t. VI, VII, XIV), première phrase de la description, abréviations développées et
  orthographe modernisée.
- **Titre anglais** : Art Institute of Chicago, notice portant le même numéro de Bartsch, sans la mention de série. Trois planches n'y
  sont pas (Dürer B. 32, Raimondi B. 16 et B. 389) : traduction littérale du titre de Bartsch.
- **Sujet** : le personnage ou la scène que nomme le titre, sans article ni attribut.
- **Période** : dates de vie de l'artiste selon l'Art Institute of Chicago.

| formulation | critères | texte identique envoyé partout |
|---|---|---|
| public-fr, public-en | titre, artiste | artiste + titre |
| spécialiste | artiste, numéro de Bartsch | artiste + « Bartsch 57 » |
| histoire-fr, histoire-en | sujet, rôle (graveur), période | sujet + « graveur » ou « engraver » |
| programme | artiste, rôle (graveur), période, type (estampe) | artiste + « graveur estampe » |

Chaque formulation part deux fois : **naïve** (le texte identique, dans le champ le plus large de la source) et **traduite** (critère par
critère, par l'instrument). La période n'entre pas dans le texte naïf : personne n'écrit un intervalle dans une boîte de recherche.

## Ce qui compte comme trouver l'œuvre

Toute épreuve de la même planche compte. Les épreuves supplémentaires ont été recensées dans la moisson du Rijksmuseum (même numéro de
Bartsch), dans l'export du Met (même titre, même date ou mêmes dimensions) et dans le relevé de la BnF. Copies et planches voisines sont exclues.

## L'issue

1. Panne : **indéterminée**.
2. Une épreuve dans les 10 premiers résultats, ou dans une liste rangée par identifiant qui tient en 10 : **trouvée**. Même calcul à 50.
3. Sinon, si un critère n'a pas pu être transmis ou si la source refuse la demande : **indemandable**.
4. Sinon, si une épreuve est renvoyée plus loin : **enfouie**. L'appartenance est contrôlée au-delà des 50 premiers résultats.
5. Sinon : **introuvable**.

L'issue 3 pèse sur le rôle, que seule la BnF accepte. On calcule donc aussi l'**issue de la liste**, qui saute la règle 3.
Une **fausse absence** est une demande naïve qui rend 0 résultat pour une œuvre conservée.

## La cause

Pour chaque échec, tous les contrôles sont notés ; la cause retenue est la première qui s'applique.

1. **Critère** : un critère n'a pas été transmis, ou le texte libre a été reporté sur un champ plus étroit.
2. **Langue** ou **description** : des mots de la demande manquent dans les notices de l'œuvre. Langue si la notice n'a pas de titre dans
   la langue de la demande. Sinon la notice est **lue à la main** : description si l'information n'y est pas. Si elle y est en d'autres mots
   de la même langue, la spec n'a pas de cause prévue : l'échec est compté **sans cause**.
3. **Indexation** : les mots y sont, mais la demande naïve, ou un critère envoyé seul, ne renvoie pas la notice.
4. **Classement** : la notice est renvoyée trop loin, ou dans une longue liste non classée.

## Écarts à la spec

- « Titre original » n'a pas de sens pour ces planches, qui n'en portent pas : l'usage spécialiste passe par le seul numéro.
- L'usage « programme » de la spec reprend « les mêmes critères » par les filtres dédiés. La version traduite de chaque demande le fait déjà.
  Il devient donc ce qu'un programme peut demander sans dépendre d'aucune langue : artiste, rôle, période, type.
- La seconde lecture des appariements n'est pas faite. Une œuvre rejetée ensuite sera retirée du calcul.

Déjà vus avant ce protocole, sur ces œuvres : une recherche `aboutActor=Eustace` au Rijksmuseum (0 résultat), et quatre contrôles
d'appartenance par identifiant. Aucune des demandes ci-dessous.
