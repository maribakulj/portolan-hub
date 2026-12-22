import concurrent.futures as cf, json, time
from notices import *
ET.register_namespace("mxc", "info:lc/xmlns/marcxchange-v2"); ET.register_namespace("dc", DC[1:-1])
ET.register_namespace("oai_dc", "http://www.openarchives.org/OAI/2.0/oai_dc/")
STRATES = [("estampe", 'bib.doctype any "i" and bib.anywhere all "estampe graveur"', 20),
           ("livre", 'bib.doctype any "a" and bib.anywhere all "graveur illustrateur"', 10)]
dev, corpus = set(json.load(open("donnees/dev_arks.json"))), []
for strate, q, cible in STRATES:
    taches = [(d, s) for d in (101, 201, 301, 401, 551) for s in ("intermarcXchange", "dublincore")]
    with cf.ThreadPoolExecutor(2) as ex:
        pages = dict(zip(taches, ex.map(lambda t: sru(q, t[1], t[0], 10), taches)))
    vus = gardes = 0
    for d in (101, 201, 301, 401, 551):
        im, dc = pages[d, "intermarcXchange"], pages[d, "dublincore"]
        for ark, rec in im.items():
            vus += 1
            if gardes < cible and ark in dc and ark not in dev and len({c for *_, cs in agents_im(rec) for c in cs}) >= 2:
                gardes += 1
                corpus.append(dict(ark=ark, strate=strate, rang=d, intermarc=ET.tostring(rec, "unicode"), dc=ET.tostring(dc[ark], "unicode")))
    print(strate, "vues", vus, "gardées", gardes)
json.dump(dict(capture=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), notices=corpus),
          open("donnees/corpus.json", "w"), ensure_ascii=False, indent=1)
