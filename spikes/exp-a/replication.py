"""Exploratoire, décidé après la mesure principale : fréquence des écarts INTERMARC -> DC BnF (V1) sur des requêtes variées."""
import concurrent.futures as cf, sys
from notices import *
from mesure import *
REQ = ['bib.doctype any "i" and bib.anywhere all "eau-forte paysage"', 'bib.doctype any "i" and bib.anywhere all "burin portrait"',
       'bib.doctype any "i" and bib.anywhere all "gravure sur bois"', 'bib.doctype any "i" and bib.anywhere all "recueil gravures"',
       'bib.doctype any "a" and bib.anywhere all "gravures sur bois graveur"', 'bib.doctype any "a" and bib.anywhere all "eaux-fortes originales"']
F = "donnees/replication.json"
if "collecte" in sys.argv:
    exclus = set(json.load(open("donnees/dev_arks.json"))) | {r["ark"] for r in json.load(open("donnees/corpus.json"))["notices"]}
    T = [(q, s) for q in REQ for s in ("intermarcXchange", "dublincore")]
    with cf.ThreadPoolExecutor(3) as ex:
        pages = dict(zip(T, ex.map(lambda t: sru(t[0], t[1], 101, 50), T)))
    vu = {}
    for i, q in enumerate(REQ):
        im, dc = pages[q, "intermarcXchange"], pages[q, "dublincore"]
        for ark in im:
            if ark in dc and ark not in exclus:
                vu.setdefault(ark, dict(ark=ark, strate=f"q{i}", intermarc=ET.tostring(im[ark], "unicode"), dc=ET.tostring(dc[ark], "unicode")))
    json.dump(dict(notices=list(vu.values())), open(F, "w"), ensure_ascii=False, indent=1)
N = json.load(open(F))["notices"]
C, cas, couples = collections.Counter(), [], collections.Counter()
for r in N:
    a0, v1 = lire("A0", r, None), lire("V1", r, None)
    for q, a in [("Q1", a) for a in set(a0[0]) | set(v1[0])] + [("Q3", None)]:
        x, y = decider(q, "A0", "E", a0, a), decider(q, "V1", "L", v1, a)
        C[q, x, y] += 1
        if x != y:
            cas.append((r["ark"][-11:], q, a, x, y, [sorted(c) for _, c in a0[0].get(a, [])] if a else a0[1], [sorted(c) for _, c in v1[0].get(a, [])] if a else v1[1]))
print(len(N), "notices"); [print(k, n) for k, n in sorted(C.items())]; [print(*c, sep=" | ") for c in cas]
