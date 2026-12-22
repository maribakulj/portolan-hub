"""Voie A : suite du second tirage de l'étape 0, même graine, même ordre, croisée avec l'Art Institute of Chicago.
python3 voie_a.py <moisson OAI> <relevé BnF étape 0> <dossier aic>  ->  donnees/voie_a.json"""

import collections
import json
import pathlib
import random
import re
import sys

ICI = pathlib.Path(__file__).parent
E0 = ICI.parent / "etape-0"
sys.path.insert(0, str(E0))
from lire_bnf import lire  # noqa: E402
from recensement import BNF  # noqa: E402
from tirage import cle, notices  # noqa: E402

RETENUS = ["Albrecht Dürer", "Marcantonio Raimondi", "Martin Schongauer"]
rijks = collections.defaultdict(lambda: collections.defaultdict(list))
for n in notices(sys.argv[1]):
    for r in n["refs"]:
        m = re.fullmatch(r"Bartsch (\d+)(?:-?\(?[a-z]\)?)?(?:\(\d+\))?", r)
        if m and n["artiste"] in RETENUS:
            rijks[n["artiste"]][m[1]].append(n)
            break
alea = random.Random(20261222)
sortie = {}
for a in RETENUS:
    bnf = collections.defaultdict(list)
    for x in {x["ark"]: x for nom in BNF[a] for x in lire(sys.argv[2], nom)}.values():
        m = next((m for r in x["refs"] if (m := re.fullmatch(r"Bartsch,.*?(\d+)", r.strip()))), None)
        if m and x["auteurs"] and any(cle(x["auteurs"][0]) in cle(nom) for nom in [a, *BNF[a]]):
            bnf[m[1]].append(x)
    aic = collections.defaultdict(list)
    for x in json.load(open(pathlib.Path(sys.argv[3]) / f"{a}.json")):
        for m in re.finditer(r"Bartsch (?:[VX]+\W+)?(?:\d+\.\d+\W+)?(\d+)", x["catalogue_display"] or ""):
            aic[m[1]].append(x)
    nums = sorted(rijks[a], key=int)
    alea.shuffle(nums)
    sortie[a] = [dict(bartsch=k, rijksmuseum=rijks[a][k], bnf=bnf.get(k, []), aic=aic.get(k, [])) for k in nums]
    print(
        a,
        len(nums),
        "numéros ; aussi BnF",
        sum(bool(x["bnf"]) for x in sortie[a]),
        "; et Chicago",
        sum(bool(x["bnf"] and x["aic"]) for x in sortie[a]),
    )
json.dump(sortie, open(ICI / "donnees/voie_a.json", "w"), ensure_ascii=False, indent=0)
