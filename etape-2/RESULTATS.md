# Étape 2 : le pilote

22 décembre 2026. Dix œuvres, trois sources, six formulations pour quatre usages, envoyées chacune en version naïve puis traduite :
360 demandes, toutes répondues. Le [protocole](PROTOCOLE.md) a été versé avant l'envoi. Tableaux complets : `donnees/bilan.md`.

**La méthode passe son critère d'arrêt, mais elle doit être corrigée avant l'étape 3.** Telle qu'exécutée, elle laisse 27 échecs sur 299
sans cause (9 %), 17 (6 %) après correction d'une erreur de codage (point 5) ; le seuil était 20 %. Ce chiffre rassure à tort : le premier contrôle
attrapait trop d'échecs, et en cachait la vraie raison.

## Ce qui a été trouvé

Œuvres trouvées sur dix, dans les 10 premiers résultats, demande naïve → demande traduite :

| formulation | BnF | Rijksmuseum | Met |
|---|---|---|---|
| grand public, français | 8 → 7 | 0 → 0 | 0 → 0 |
| grand public, anglais | 0 → 0 | 0 → 0 | 8 → 8 |
| spécialiste (n° de Bartsch) | 10 → 10 | 0 → 0 | 0 → 0 |
| historien de l'art, français | 0 → 3 | 0 → 0 | 1 → 1 |
| historien de l'art, anglais | 0 → 0 | 0 → 0 | 2 → 3 |
| programme | 0 → 0 | 0 → 0 | 0 → 0 |

L'ordre des institutions change avec la formulation, ce qui va dans le sens de H1. La langue pèse le plus : la BnF ne trouve rien en anglais
par le titre, le Met rien en français. Sur 180 demandes naïves pour des œuvres toutes conservées, **97 rendent zéro résultat**.

L'usage « programme » ne trouve rien parce que le seuil ne lui convient pas : il énumère au lieu de viser. Si l'on demande plutôt si l'œuvre
est dans la liste entière, le Rijksmuseum et le Met la contiennent dix fois sur dix, la BnF cinq. Les cinq Schongauer y sont datés « [14..] »,
et le filtre d'années les écarte.

## Ce que le pilote a révélé de faux

1. **Un critère perdu n'explique pas une absence.** Ne pas pouvoir transmettre le rôle élargit la liste ; cela ne peut pas faire disparaître
   l'œuvre. Le protocole plaçait pourtant ce contrôle en premier et lui attribuait 136 échecs. La suite révisée ne le retient que si le critère
   perdu désignait l'œuvre et que la liste est trop longue, ou si le texte libre est allé dans un champ plus étroit : il en reste 80. En tout, 73
   échecs sur 299 changent de cause.
2. **Il manque une cause : le vocabulaire.** « Saint James Major » contre « St. James the Greater », « Nativity » contre « Adoration of the
   Shepherds », « étoiles » contre « étoilée » : même langue, information présente, autres mots. Vingt échecs.
3. **L'instrument filtrait mal les dates au Rijksmuseum.** L'API compare le motif à la date écrite, « c. 1470 - 1491 » : « 14?? » écartait toutes
   les fourchettes, « \*14??\* » les garde. Corrigé, et ajouté à la sonde. Huit demandes « programme » passent d'introuvable à enfouie.
4. **Le protocole condamnait le Rijksmuseum.** Il demande en français et en anglais, jamais en néerlandais. La BnF et le Met ont chacun une
   formulation dans leur langue, pas lui. Ses zéros mesurent en partie ce choix.
5. Le texte naïf « graveur estampe » n'avait pas été codé comme français, contre le protocole. Corrigé.

Les résultats tels qu'exécutés sont dans `donnees/issues-telles-quelles.json` ; ceux du tableau, après les corrections 3 et 5, dans
`donnees/issues.json`. Les corrections ne changent aucun nombre du tableau ci-dessus.

## Les causes, suite révisée

| source | critère | langue | description | vocabulaire | indexation | classement | échecs |
|---|---|---|---|---|---|---|---|
| BnF | 0 | 40 | 0 | 4 | 13 | 25 | 82 |
| Rijksmuseum | 70 | 38 | 0 | 2 | 0 | 10 | 120 |
| Met | 10 | 48 | 10 | 14 | 5 | 10 | 97 |

Aucun échec n'y reste sans cause, mais cette suite a été ajustée sur ces mêmes échecs : ce n'est pas une preuve. Il faut l'éprouver sur d'autres
œuvres. La description pauvre n'explique que 10 échecs, les numéros de Bartsch absents du Met, ce qui va dans le sens de H2. **135 échecs
portent au moins deux signes à la fois** : la cause retenue dépend donc de l'ordre des contrôles, et il faudra publier les deux.

## À ne pas conclure

- **Le 10 sur 10 de la BnF par le numéro de Bartsch est acquis d'avance** : les œuvres ont été recrutées par ce numéro. De même, partir
  d'œuvres décrites à la pièce et numérotées favorise la description, donc H2.
- Les titres français viennent de Bartsch, que la BnF cite dans ses notices : c'est un avantage pour elle.
- « Graveur » se trouve dans les notices de la BnF surtout parce qu'elles citent *Le peintre **graveur***. Ce mot n'y prouve rien sur le rôle.
- Dix œuvres, trois artistes. Les demandes sur une même œuvre ne sont pas indépendantes, et aucun intervalle n'est donné.
- La lecture à la main (`lecture.json`) a été faite par Claude seul. Personne ne l'a encore relue, pas plus que les appariements.

## Pour l'étape 3

Ces quatre points ont été adoptés le 22 décembre 2026 et inscrits au § 3 de la spec.

1. Adopter la suite révisée, avec la cause **vocabulaire**, et publier à côté le nombre de signes.
2. Ajouter une formulation en néerlandais, tirée d'une autorité extérieure au Rijksmuseum, ou comparer chaque source dans sa langue d'une part,
   dans une langue étrangère d'autre part.
3. Juger l'usage « programme » sur la présence dans la liste entière.
4. Ne pas recruter toutes les œuvres par Bartsch, ou retirer l'usage « spécialiste » de la comparaison à la BnF et au Rijksmuseum.

## Rejouer

```bash
mkdir -p /tmp/pilote && tar -C /tmp/pilote -xJf etape-2/donnees/journal.tar.xz
```
```bash
uv run python etape-2/pilote.py /tmp/pilote --rejouer && python3 etape-2/bilan.py
```

Le journal contient toutes les réponses brutes ; le rejeu, sans réseau, redonne `issues.json` à l'identique. Pour les résultats tels qu'exécutés :
même commande sur la version `ed6bc99`.
