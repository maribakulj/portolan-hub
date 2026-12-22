"""Condition d'arrêt de l'étape 1 : relire par leur identifiant les notices des dix œuvres, et vérifier que ce sont les bonnes.
    uv run python etape-1/relecture.py [--journal DOSSIER | --rejouer DOSSIER]"""
import json
import pathlib
import re
import sys
from concurrent.futures import ThreadPoolExecutor

from portolan import SOURCES, Direct, Notice, Rejeu

RACINE = pathlib.Path(__file__).parent.parent
oeuvres = json.loads((RACINE / "etape-0/donnees/oeuvres.json").read_text(encoding="utf-8"))
mode, dossier = (sys.argv[1], pathlib.Path(sys.argv[2])) if len(sys.argv) == 3 else (None, None)


def attendues(nom, o):
    if nom == "bnf":
        return [n["ark"] for n in o["bnf"]]
    return [o["rijksmuseum"]["id"]] if nom == "rijksmuseum" else [str(o["met"])]


def controle(nom, o, n):
    """L'identifiant demandé est celui de la notice, et la notice parle bien de l'œuvre."""
    if nom == "met":
        j = json.loads(n.brut)
        return str(j["objectID"]) == n.id and o["artiste"].split()[-1] in j["artistDisplayName"], j["title"]
    numero = re.search(rf"Bartsch\D{{0,12}}{o['bartsch']}\b", n.brut) is not None
    if nom == "bnf":  # la réponse recopie la requête : on lit l'identifiant de la notice, pas n'importe quelle occurrence
        ident = re.findall(r"<srw:recordIdentifier>([^<]*)<", n.brut) == [n.id]
    else:
        ident = json.loads(n.brut)["id"].endswith("/" + n.id)
    return ident and numero, "Bartsch retrouvé" if numero else "numéro Bartsch absent"


def relire(nom):
    t = Rejeu(dossier / nom) if mode == "--rejouer" else Direct(dossier / nom if dossier else None)
    s, lignes = SOURCES[nom](t), []
    for o in oeuvres:
        for i in attendues(nom, o):
            n = s.notice(i)
            bon, detail = controle(nom, o, n) if isinstance(n, Notice) else (False, f"{type(n).__name__} : {n.motif}")
            lignes.append((bon, f"{'oui' if bon else 'NON'}  {nom:12} {o['artiste']} B. {o['bartsch']:4} {i:26} {detail}"))
    return lignes


with ThreadPoolExecutor(3) as ex:
    tout = [x for r in ex.map(relire, SOURCES) for x in r]
print("\n".join(t for _, t in tout))
print(f"\n{sum(b for b, _ in tout)} notices relues et contrôlées sur {len(tout)}")
sys.exit(0 if all(b for b, _ in tout) else 1)
