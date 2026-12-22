"""Notices de l'Art Institute of Chicago, artiste par artiste : python3 aic.py <dossier de sortie> <artiste>..."""

import json
import pathlib
import sys
import time
import urllib.parse
import urllib.request

CHAMPS = (
    "id,title,alt_titles,artist_title,date_display,catalogue_display,classification_title,dimensions,image_id,medium_display,subject_titles"
)
d = pathlib.Path(sys.argv[1])
d.mkdir(exist_ok=True)
for a in sys.argv[2:]:
    tout, page, pages = [], 1, 1
    while page <= min(pages, 10):  # l'API s'arrête à 1000 résultats
        u = "https://api.artic.edu/api/v1/artworks/search?" + urllib.parse.urlencode(
            {"query[match_phrase][artist_title]": a, "fields": CHAMPS, "limit": 100, "page": page}
        )
        for _i in range(5):
            try:
                j = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-probe"}), timeout=40))
                break
            except OSError:
                time.sleep(3)
        else:
            sys.exit(f"PANNE {a}")
        tout += j["data"]
        pages = j["pagination"]["total_pages"]
        page += 1
        time.sleep(0.3)
    (d / f"{a}.json").write_text(json.dumps(tout, ensure_ascii=False))
    print(a, j["pagination"]["total"], len(tout), flush=True)
