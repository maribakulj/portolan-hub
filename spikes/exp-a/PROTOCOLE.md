# Test court d'EXP-A : protocole

Figé avant la mesure. Code jetable : il sert à décider s'il faut construire Portolan, pas à le construire.

**Question.** Sur des notices réelles et des transformations réelles, la répondabilité apprend-elle quelque chose que ne disent
ni un rapport de pertes (Palomar) ni un simple diff de valeurs ?

**Unités.** 30 notices du catalogue général de la BnF : 20 estampes (`bib.doctype any "i"`, « estampe graveur ») et 10 livres
illustrés (`bib.doctype any "a"`, « graveur illustrateur »). Prises aux rangs 101, 201, 301, 401 et 551 (dix par rang) hors lot de développement
(rangs 1-50 et 501-550), dans l'ordre, en gardant celles qui portent au moins deux codes de rôle
distincts. Échantillon riche en rôles, ordonné par le moteur de la BnF : il ne représente pas le catalogue.
La table des codes de rôle vient d'un lot de développement disjoint (`dev_roles.py`, 200 notices).

**Représentations.**
- A0 : INTERMARC diffusé par le SRU (référence documentaire, pas la vérité ; il peut manquer des informations que V1 possède).
- V1 : Dublin Core produit par la BnF pour la même notice.
- V2 : INTERMARC → Dublin Core par Palomar.
- V3 : Dublin Core de la BnF → MODS par Palomar (la chaîne d'un agrégateur).

**Questions.** Q1 et Q2 portent sur chaque couple (notice, agent) ; les agents sont ceux de A0 et de V1 réunis.
- Q1 : l'agent est-il documenté comme graveur ? (code 0410)
- Q2 : l'agent est-il documenté comme créateur ? (0070, 0312, 0410, 0440, 0480, 0522, 0BE0)
- Q3 : la notice est-elle publiée avant 1800 ? (260 $d). Clôture déclarée : une notice a une seule date de publication ; un
  intervalle entièrement postérieur réfute, un intervalle à cheval laisse indéterminé.

**Règles d'admissibilité.**
- E (explicite) : le rôle ou le type de date doit être porté par un élément ou un code dédié. `dc:creator` vaut pour Q2, pas
  `dc:contributor` ; `dc:date` n'est pas typée ; `mods:dateIssued` l'est.
- L (libellé) : E, plus le libellé de rôle placé en fin de chaîne (« … (dates). Graveur ») et `dc:date` lue comme date de publication.
  La profession inscrite entre parenthèses (« ; graveur ») n'est jamais un rôle.

**États.** appuyé, réfuté, indéterminé, conflit ; aucune réfutation tirée d'une absence.

**Concurrents.** Chacun prédit « conservé » ou « perdu » pour chaque décision tranchée dans A0.
- Pertes Palomar (V2, V3) : perdu si une perte de l'export nomme, pour cette notice, le champ qui porte la preuve.
- Diff de valeurs (toutes) : conservé si le nom et le libellé du rôle (ou la date) se retrouvent dans la sortie.

**Critère.** EXP-A mérite d'être poursuivie si, pour au moins une transformation réelle, 10 % au moins des décisions divergent de ce
qu'annoncent **les deux** concurrents disponibles, ou si des appuis apparaissent sans qu'aucun ne le signale, et si la relecture de
ces cas montre autre chose que des défauts du script. Un écart qui découle de la seule définition de E est compté à part.
