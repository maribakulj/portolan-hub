"""Relève toutes les images fixes d'un artiste au catalogue général (INTERMARC), une requête à la fois.
python3 releve_bnf.py <dossier de sortie> <artiste>...   Une panne arrête tout : pas de relevé partiel pris pour un relevé complet."""

import pathlib
import re
import sys
import time
import urllib.parse
import urllib.request

d = pathlib.Path(sys.argv[1])
d.mkdir(exist_ok=True)
for a in sys.argv[2:]:
    q, debut, total = (
        f'bib.author all "{a}" and bib.doctype any "i" and bib.technicaldata any "est. est lithogr lithographie estampe eau-forte"',
        1,
        1,
    )
    while debut <= total:
        f = d / f"{a.replace(' ', '_')}-{debut:05}.xml"
        if not f.exists():
            u = "https://catalogue.bnf.fr/api/SRU?" + urllib.parse.urlencode(
                dict(
                    version="1.2",
                    operation="searchRetrieve",
                    query=q,
                    recordSchema="intermarcXchange",
                    startRecord=debut,
                    maximumRecords=200,
                )
            )
            for _i in range(15):
                try:
                    b = (
                        urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-probe"}), timeout=60)
                        .read()
                        .decode()
                    )
                    if "numberOfRecords" in b:
                        break
                except OSError as e:
                    print("reprise", a, debut, e, flush=True)
                time.sleep(6)
            else:
                sys.exit(f"PANNE {a} {debut}")
            f.write_text(b)
            time.sleep(1.5)
        total = int(re.search(r"numberOfRecords>(\d+)", f.read_text())[1])
        print(a, debut, "/", total, flush=True)
        debut += 200
print("FINI")
