"""Hors protocole : que coûte la forme du nom de l'artiste ? uv run python etape-3/noms.py JOURNAL [--rejouer]  ->  donnees/noms.json
Repose les demandes traduites « public » (langue de la source) et « programme » pour Corot et Manet, avec la forme du Rijksmuseum."""

import json
import pathlib
import sys
from concurrent.futures import ThreadPoolExecutor

ICI = pathlib.Path(__file__).parent
sys.path[:0] = [str(ICI), str(ICI.parent / "etape-2")]
import bilan  # noqa: E402
from mesure import RYTHMES, bloque, demandes  # noqa: E402
from pilote import Memoire, juger, renvoyee  # noqa: E402

from portolan import SOURCES, Reponse  # noqa: E402

FORMES = {"Jean-Baptiste Camille Corot": "Camille Corot", "Édouard Manet": "Edouard Manet"}  # clé : libellé anglais


def refaire(nom, oeuvres, journal, rejouer):
    s, li = SOURCES[nom](Memoire(journal / "noms" / nom, rejouer)), []
    s.intervalle = RYTHMES.get(nom, s.intervalle)
    for o in oeuvres:
        o = o | dict(artiste=dict.fromkeys(o["artiste"], FORMES[o["artiste"]["en"]]))
        for f in ("public-" + bilan.PROPRE[nom], "programme"):
            d = demandes(o, f)[1]
            r = bloque(s.chercher(d))
            if not isinstance(r, Reponse):
                sys.exit(f"{nom} : {r} ; relancer")
            cibles = o["cibles"][nom]
            loin = True if any(y.id in cibles for y in r.resultats) else False if r.complete else renvoyee(s, d, cibles)
            li.append(
                dict(
                    source=nom,
                    oeuvre=o["oeuvre"],
                    formulation=f,
                    demande=d.criteres(),
                    total=r.total,
                    issue_liste=juger(r, 10, cibles, loin)[0],
                )
            )
    return li


if __name__ == "__main__":
    J, R = pathlib.Path(sys.argv[1]), "--rejouer" in sys.argv
    oeuvres = [o for o in bilan.charger("../demandes.json") if o["artiste"]["en"] in FORMES]
    avant = {(x["source"], x["oeuvre"], x["formulation"]): x for x in bilan.charger("issues.json") if x["version"] == "traduite"}
    with ThreadPoolExecutor(3) as ex:
        L = [x for li in ex.map(lambda n: refaire(n, oeuvres, J, R), SOURCES) for x in li]
    for x in L:
        x["avant"] = avant[x["source"], x["oeuvre"], x["formulation"]]["issue_liste"]
        print(x["source"], x["oeuvre"], x["formulation"], x["avant"], "→", x["issue_liste"], x["total"])
    (ICI / "donnees/noms.json").write_text("[\n" + ",\n".join(json.dumps(x, ensure_ascii=False) for x in L) + "\n]\n", encoding="utf-8")
