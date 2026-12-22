"""Table code INTERMARC -> libellé DC, sur un lot de développement disjoint de l'échantillon."""
import collections, json, time
from notices import *
T, arks = collections.defaultdict(collections.Counter), set()
for q in ('bib.doctype any "i" and bib.anywhere all "estampe graveur"',
          'bib.doctype any "a" and bib.anywhere all "graveur illustrateur"'):
    for debut in (1, 501):
        im, dc = sru(q, "intermarcXchange", debut, 50), sru(q, "dublincore", debut, 50)
        print(q[:22], debut, len(im), len(dc))
        for ark in im.keys() & dc.keys():
            arks.add(ark)
            d = collections.defaultdict(list)
            for e in dc[ark]:
                if local(e) in ("creator", "contributor") and e.text:
                    n, r = agent_dc(e.text); d[cle(n)] += [(x, local(e)) for x in r]
            for _, nom, codes in agents_im(im[ark]):
                if len(codes) == 1 and len({x for x, _ in d[cle(nom)]}) == 1: T[codes[0]][d[cle(nom)][0]] += 1
                elif not d[cle(nom)]:
                    for c in codes: T[c][("—absent du DC—", "")] += 1
        time.sleep(1)
for c in sorted(T): print(c, T[c].most_common(3))
json.dump(sorted(arks), open("donnees/dev_arks.json", "w"), indent=0)
print(len(arks))
