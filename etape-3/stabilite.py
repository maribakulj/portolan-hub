"""Les réponses tiennent-elles ? python3 etape-3/stabilite.py JOURNAL SOURCE PAUSE  ->  JOURNAL/SOURCE/stabilite.jsonl
Repose toutes les recherches revenues vides et 40 recherches pleines tirées au sort, une fois, après la mesure ; compare le total et les
identifiants. Ne corrige rien : une réponse qui change est publiée comme telle. Reprend où il s'est arrêté ; s'arrête au premier refus."""

import json
import pathlib
import random
import re
import sys
import time
import urllib.error
import urllib.request

IDS = dict(met=r'"objectIDs":(\[[^]]*\])', rijksmuseum=r'"id":"https://id\.rijksmuseum\.nl/(\d+)"', bnf=r"<srw:recordIdentifier>([^<]*)")
TOTAL = dict(met=r'"total":\s*(\d+)', rijksmuseum=r'"totalItems":\s*(\d+)', bnf=r"<srw:numberOfRecords>(\d+)")
CHERCHE = dict(met="/search?", rijksmuseum="/search/", bnf="query=")


def lire(nom, corps):
    t = re.search(TOTAL[nom], corps)
    return int(t[1]) if t else None, re.findall(IDS[nom], corps)


def main(journal, nom, pause):
    d = pathlib.Path(journal) / nom
    ech = [json.loads(x) for x in (d / "echanges.jsonl").read_text(encoding="utf-8").splitlines()]
    ech = {x["url"]: x for x in ech if x["statut"] == 200 and CHERCHE[nom] in x["url"]}
    lus = {u: lire(nom, x["corps"]) for u, x in ech.items()}
    illisibles = [u for u, (t, _) in lus.items() if t is None]
    vides = [u for u, (t, _) in lus.items() if t == 0]
    pleines = random.Random(20261222).sample(sorted(u for u, (t, _) in lus.items() if t), 40)
    f = d / "stabilite.jsonl"
    faits = {json.loads(x)["url"] for x in f.read_text(encoding="utf-8").splitlines()} if f.is_file() else set()
    print(nom, len(vides), "vides ;", len(pleines), "pleines ;", len(illisibles), "sans total", flush=True)
    with f.open("a", encoding="utf-8") as sortie:
        for u in vides + pleines:
            if u in faits:
                continue
            q = urllib.request.Request(u, headers={"User-Agent": "portolan/0.1", "Accept": ech[u]["accept"]})
            try:
                with urllib.request.urlopen(q, timeout=90) as r:
                    t, ids = lire(nom, r.read().decode("utf-8"))
            except urllib.error.HTTPError as e:
                sys.exit(f"Error: {nom} refuse, HTTP {e.code} ; attendre")
            except OSError:
                time.sleep(20)
                continue
            avant, ids_avant = lus[u]
            ligne = dict(url=u, avant=avant, apres=t, memes_ids=ids == ids_avant, heure_avant=ech[u]["heure"])
            sortie.write(json.dumps(ligne, ensure_ascii=False) + "\n")
            sortie.flush()
            time.sleep(pause)
    li = [json.loads(x) for x in f.read_text(encoding="utf-8").splitlines()]
    print(
        nom,
        "stabilité :",
        len(li),
        "reposées ;",
        sum(x["avant"] != x["apres"] for x in li),
        "totaux changés ;",
        sum(x["avant"] == x["apres"] and not x["memes_ids"] for x in li),
        "listes changées",
        flush=True,
    )


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], float(sys.argv[3]))
