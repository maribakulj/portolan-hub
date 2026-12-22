# Étape 3 : protocole de la mesure

Écrit et versé le 22 décembre 2026, **avant l'envoi de toute demande**. Cinquante œuvres, trois sources, quatre usages. Les règles non répétées ici
sont celles de la [spec](../SPEC.md) (§ 3) et du [recrutement](RECRUTEMENT.md) ; les choix et leurs raisons sont dans [DECISIONS.md](DECISIONS.md).

## Les œuvres

`donnees/oeuvres.json` : 20 œuvres recrutées par numéro de Bartsch (voie A), 30 sans numéro (voie B), aucune du pilote. Toute épreuve de la même
planche compte ; les cibles de chaque source ont été recensées avant l'envoi. Personne d'autre que Claude n'a relu les appariements.

## Les demandes

Dans `demandes.json`. Aucun mot ne vient des trois sources interrogées.

| élément | origine |
|---|---|
| titre anglais | Art Institute of Chicago, sans la mention de série, une coquille corrigée (« Potipher ») |
| titres français et néerlandais, sujets | traducteur isolé : il n'a vu que l'artiste, le titre anglais et le sujet anglais, sans outil de recherche. Titre usuel s'il en connaît un, traduction sinon ; le statut est noté |
| sujet anglais | terme tiré du titre anglais, au premier des cas suivants : scène ou motif consacré, personne nommée, lieu nommé, métier ou condition, animal, activité, objet |
| nom de l'artiste | libellé de Wikidata dans la langue de la demande ; libellé anglais quand la demande n'a pas de langue |
| numéro | voie A : Bartsch. Voie B : le catalogue que Chicago cite le plus souvent pour l'artiste (à égalité, le plus ancien), s'il est donné pour l'œuvre ; sinon le premier donné |
| période | dates de vie de l'artiste selon Chicago |
| rôle | graveur ; lithographe pour les quatre lithographies |

| formulation | critères | texte identique envoyé partout |
|---|---|---|
| public-fr, -en, -nl | titre, artiste | artiste + titre |
| spécialiste | artiste, numéro | artiste + numéro |
| spécialiste-premier | artiste, premier numéro donné par Chicago, quand il diffère (13 œuvres) | artiste + numéro |
| histoire-fr, -en, -nl | sujet, rôle, période | sujet + métier dans la langue |
| programme | artiste, rôle, période, type | artiste + « graveur estampe » ou « lithographe estampe » |

Chacune part deux fois, **naïve** (texte identique) et **traduite** (critère par critère). « Spécialiste-premier » ne sert qu'à vérifier que le
choix du catalogue ne décide pas du résultat ; il n'entre dans aucun total.

## L'issue

Calculée par le programme, sans intervention. Une panne donne **indéterminée**, redemandée, jamais comptée comme échec. **Trouvée** : une épreuve dans les
10 premiers résultats ou, si la liste est rangée par identifiant, dans une liste entière de 10 au plus. **Programme** : trouvée si une épreuve est
dans la liste entière que la source permet d'atteindre. Même calcul à 50. **Indemandable** : demande refusée, ou critère désignant l'œuvre
(titre, sujet, numéro) non transmis, et œuvre non trouvée. Une **fausse absence** est une demande naïve qui rend 0 résultat.

## La cause

Suite révisée de la spec : critère ; langue, vocabulaire ou description ; indexation ; classement. Tous les signes sont publiés à côté.

Quand des mots de la demande manquent dans une notice qui a un titre dans la même langue, il faut lire. Deux lecteurs séparés (deux instances d'un modèle de langue)
reçoivent la notice, la demande et les mots absents, sans la source nommée ni les hypothèses. Ils répondent *vocabulaire* (la notice dit
la même chose autrement) ou *description* (elle ne le dit pas). **En cas de désaccord, on retient « description »**, ce qui joue contre H2. Leur accord est publié.
**Arrêt : si plus d'un échec sur cinq reste sans cause, la méthode est à revoir et l'article ne donne aucune répartition des causes.**

## Les hypothèses

Unité : l'œuvre. Tous les intervalles à 95 % viennent de 10 000 rééchantillonnages des œuvres, séparément dans chaque voie.

**Résultat principal** : demandes traduites, à 10 résultats. Un taux par source et par usage :
- *grand public* et *historien* : la langue des notices de la source (français pour la BnF, néerlandais pour le Rijksmuseum, anglais pour le Met) ;
  les langues étrangères sont données à part, comme leur moyenne ;
- *spécialiste* : voie B seulement ;
- *programme* : liste entière.

**H1**, l'ordre des institutions change selon l'usage.
- *Soutenue* : il existe deux sources S et T et deux usages tels que S dépasse T dans l'un, T dépasse S dans l'autre, et que les deux écarts ont un
  intervalle qui exclut zéro.
- *Réfutée* : le même ordre vaut pour les quatre usages, à égalités près.
- *Indécise* sinon.

**H2**, la description n'explique pas la majorité des échecs.
- *Soutenue* : la borne haute de la part « description » est sous 50 %. *Réfutée* : cette part atteint 50 %. *Indécise* sinon.
- Dénominateur : tous les échecs des demandes traduites des quatre usages, dans les trois langues.
- Donnée aussi : en comptant « vocabulaire » comme description ; dans la langue de la source seulement ; sur les demandes naïves ; par voie.

**La question elle-même** (institution, usage, ou leur rencontre) : le tableau de 3 sources × 4 usages est décomposé en effet de la source, effet de l'usage et
interaction, chacun en part de la variation totale entre cases. La même décomposition est faite sur les 8 formulations, langue comprise.

**Ce qui n'est pas prévu** sera donné comme exploratoire.

## Limites connues d'avance

- Des demandes construites ne sont pas des demandes réelles. Traub et al. (2016) montrent que l'écart peut être grand.
- Les œuvres ont été repérées à la BnF et au Met par le sujet du titre, ce qui favorise les notices au titre parlant, donc le succès du grand public.
- La présence à Chicago favorise les œuvres largement conservées.
- Le traducteur connaît un titre usuel pour 36 œuvres en français et 11 en néerlandais. Cela avantage la BnF chez le grand public : le résultat est donné
  aussi pour les seuls titres traduits.
- La célébrité ne sera pas analysée : 3 œuvres sur 50, peut-être 4, ont un article Wikipédia.
- Les taux décrivent l'interface interrogée (SRU, Search API, API de collection), pas le site que voit le public.

Déjà vu avant ce protocole : les notices des œuvres, lues pour les apparier. Aucune des demandes ci-dessous n'a été envoyée.
