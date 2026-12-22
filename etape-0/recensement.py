"""Combien de planches (numéros de Bartsch) chaque source décrit-elle à la pièce, pour les douze artistes éligibles ? Puis second tirage.
python3 recensement.py <moisson OAI> <relevé BnF>  ->  donnees/second_tirage.json"""
import collections, json, pathlib, random, re, sys
from lire_bnf import lire
from tirage import notices, cle
BNF = {"Albrecht Dürer": ["Albrecht Dürer"], "Cornelis Dusart": ["Dusart"], "Ferdinand Bol": ["Ferdinand Bol"], "Georg Pencz": ["Pencz"], "Hans Brosamer": ["Brosamer"],
       "Hans Burgkmair (I)": ["Burgkmair"], "Jacob Binck": ["Binck"], "Jan Lievens": ["Lievens"], "Lucas van Leyden": ["Lucas van Leyden", "Lucas de Leyde"],
       "Marcantonio Raimondi": ["Raimondi"], "Marco Dente": ["Marco Dente"], "Martin Schongauer": ["Schongauer"]}
def technique(mots):
    t = " ".join(mots).lower()
    return "bois" if "bois" in t or "woodcut" in t else "taille-douce" if re.search(r"burin|eau-forte|pointe|taille", t) else "?"
if __name__ == "__main__":
    rijks = collections.defaultdict(lambda: collections.defaultdict(list))
    for n in notices(sys.argv[1]):
        for r in n["refs"]:
            m = re.fullmatch(r"Bartsch (\d+)(?:-?\(?[a-z]\)?)?(?:\(\d+\))?", r)
            if m and n["artiste"] in BNF: rijks[n["artiste"]][m[1]].append(n); break
    bnf, tous = {}, {}
    for a, noms in BNF.items():
        vus = {x["ark"]: x for nom in noms for x in lire(sys.argv[2], nom)}
        d = collections.defaultdict(list)
        for x in vus.values():
            m = next((m for r in x["refs"] if (m := re.fullmatch(r"Bartsch,.*?(\d+)", r.strip()))), None)
            if m and x["auteurs"] and any(cle(x["auteurs"][0]) in cle(nom) for nom in [a, *noms]): d[m[1]].append(x)
        bnf[a], tous[a] = d, vus
        print(f"{a:22} Rijksmuseum {len(rijks[a]):4} numéros | BnF {len(vus):4} notices, {len(d):4} numéros décrits à la pièce | communs {len(set(d) & set(rijks[a])):4}")
    ok = sorted(a for a in bnf if len(bnf[a]) >= 10); print("retenus :", ok)
    alea = random.Random(20261222); sortie = {}
    for a in ok:
        nums = sorted(rijks[a], key=int); alea.shuffle(nums); sortie[a] = []
        for k in nums[:14]:
            sortie[a].append(dict(bartsch=k, rijksmuseum=rijks[a][k], bnf=bnf[a].get(k, [])))
            print(a, "B.", k, "|", [n["titres"][:2] for n in rijks[a][k]][:3], rijks[a][k][0]["date"], rijks[a][k][0]["dim"][:1], "|| BnF", [(x["ark"][-11:], x["titre"][:60], technique(x["nature"]), x["dim"][:1]) for x in bnf[a].get(k, [])][:4])
    json.dump(sortie, open(pathlib.Path(__file__).parent / "donnees/second_tirage.json", "w"), ensure_ascii=False, indent=1)
