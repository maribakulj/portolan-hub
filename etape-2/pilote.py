"""Pilote : uv run python etape-2/pilote.py JOURNAL [--rejouer] [--sources bnf,met] [--oeuvres N]
Envoie les demandes, juge chaque issue et note tous les contrôles de cause. Relancé, il ne redemande que ce qui manque au journal
ou s'est soldé par une panne. Avec --rejouer, aucune connexion. Écrit donnees/issues.json (sauf avec --oeuvres)."""
import argparse
import json
import pathlib
import re
import unicodedata
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace

from portolan import SOURCES, Demande, Direct, HorsJournal, Notice, Panne, Refus, Reponse
from portolan.sources.base import Page
from portolan.transport import Echange

ICI = pathlib.Path(__file__).parent
FORMULATIONS = ("public-fr", "public-en", "specialiste", "histoire-fr", "histoire-en", "programme")
VIDES = set("le la les l de du des d un une et a au aux the of and an in by with s".split())


class Memoire:
    """Une requête n'est faite qu'une fois ; ce qui est déjà au journal n'est pas redemandé, sauf les pannes."""

    def __init__(self, dossier, rejouer):
        self.vus, f = {}, dossier / "echanges.jsonl"
        if f.is_file():
            for ligne in f.read_text(encoding="utf-8").splitlines():
                e = Echange(**json.loads(ligne))
                self.vus[e.url, e.accept] = e
        self.direct = None if rejouer else Direct(dossier, essais=12, attente=1.0)
        self.neufs = set()

    def lire(self, url, accept="*/*", intervalle=0.2):
        k = url, accept
        if k not in self.vus or (self.direct and self.vus[k].en_panne and k not in self.neufs):
            if not self.direct:
                raise HorsJournal(url)
            self.vus[k] = self.direct.lire(url, accept, intervalle)
            self.neufs.add(k)
        return self.vus[k]


# --- demandes -----------------------------------------------------------------------------------------------------
def demandes(o, f):
    """(naïve, traduite) pour une œuvre et une formulation."""
    a, langue = o["artiste"], f[-2:]
    if f.startswith("public"):
        t = o[f"titre_{langue}"]
        return Demande(texte=f"{a} {t}"), Demande(titre=t, artiste=a)
    if f == "specialiste":
        r = f"Bartsch {o['bartsch']}"
        return Demande(texte=f"{a} {r}"), Demande(artiste=a, reference=r)
    periode = tuple(o["periode"])
    if f.startswith("histoire"):
        s = o[f"sujet_{langue}"]
        return Demande(texte=f"{s} {'graveur' if langue == 'fr' else 'engraver'}"), Demande(sujet=s, role="graveur", periode=periode)
    return Demande(texte=f"{a} graveur estampe"), Demande(artiste=a, role="graveur", periode=periode, type="estampe")


# --- lecture des notices ------------------------------------------------------------------------------------------
def mots(s):
    s = "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c)).lower()
    return set(re.findall(r"[a-z0-9]+", s)) - VIDES


def chaines(x, cles=None, cle=None):
    """Toutes les chaînes d'un JSON, sauf adresses ; `cles` restreint aux champs nommés."""
    if isinstance(x, dict):
        for k, v in x.items():
            yield from chaines(v, cles, k)
    elif isinstance(x, list):
        for v in x:
            yield from chaines(v, cles, cle)
    elif isinstance(x, str) and (cles is None or cle in cles) and not x.startswith("http"):
        yield x


NL, EN = "300388256", "300388277"


def lire_notice(nom, brut):
    """(texte de la notice, langues de ses titres)"""
    if nom == "bnf":
        sous = [x for x in ET.fromstring(brut).iter() if x.tag.endswith("}subfield") and x.get("code") not in "13w"]
        return " ".join(x.text or "" for x in sous), {"fr"}
    j = json.loads(brut)
    if nom == "met":
        return " ".join(chaines(j)), {"en"}
    titres = [x for x in j["identified_by"] if x["type"] == "Name" and "300404670" in json.dumps(x.get("classified_as", []))]
    langues = {c for x in titres for c, aat in (("nl", NL), ("en", EN)) if aat in json.dumps(x.get("language", []))}
    return " ".join(chaines(j, {"content", "@value", "_label"})), langues


# --- jugement -----------------------------------------------------------------------------------------------------
def renvoyee(s, d, cibles):
    """Une épreuve est-elle quelque part dans la liste entière ? None : on ne sait pas."""
    if s.nom == "met":
        r = s.chercher(replace(d, limite=s.portee))
        if not isinstance(r, Reponse):
            return None
        vue = bool({x.id for x in r.resultats} & set(cibles))
        return vue or (False if r.total <= len(r.resultats) else None)  # liste coupée à 10 000 : on ne sait pas
    params = s.traduire(d).params
    if s.nom == "bnf":
        cql = params["query"] + ' and bib.persistentid any "' + " ".join(cibles) + '"'
        essais = [s.paginer(params | {"query": cql}, 0, 1)]
    else:
        essais = [params | {"objectNumber": inv} for inv in cibles.values()]
    pages = [s.page(s.url(p))[0] for p in essais]
    if any(isinstance(p, Page) and p.total for p in pages):
        return True
    return None if any(isinstance(p, Panne) for p in pages) else False


def juger(r, seuil, cibles, loin):
    """Issue de la liste au seuil donné, et rang si la liste est classée."""
    rang = next((x.rang for x in r.resultats if x.id in cibles), None)
    if r.ordre == "par identifiant" or r.total <= seuil:
        proche = rang is not None and r.total <= seuil
    else:
        proche = rang is not None and rang <= seuil
    issue = "trouvée" if proche else "enfouie" if rang or loin else "indéterminée" if loin is None else "introuvable"
    return issue, None if r.ordre == "par identifiant" else rang


def controles(s, d, naive, langue, r, issue, cibles, notices):
    """Tous les signes de cause, sans choisir : {critère, mots absents, langue, indexation, classement}."""
    c = {"critere": [n.critere for n in getattr(r, "non_traduits", ())]}
    if isinstance(r, Refus):
        c["critere"] = ["demande refusée"]
    if naive and not s.traduire(d).traduits[0].dedie:
        c["critere"].append("texte")
    envoyes = {t.critere for t in s.traduire(d).traduits}
    textes = {k: v for k, v in d.criteres().items() if k in envoyes and k in ("texte", "titre", "artiste", "sujet", "reference")}
    voulus = set().union(*(mots(v) for v in textes.values())) if textes else set()
    lues = [(mots(t), l) for t, l in notices]
    c["absents"] = sorted(min((voulus - m for m, _ in lues), key=len))
    c["langue"] = bool(c["absents"]) and langue is not None and not any(langue in l for _, l in lues)
    c["indexation"] = []
    if not c["absents"] and issue == "introuvable":
        if naive:
            c["indexation"] = ["texte"] if "texte" not in c["critere"] else []
        else:
            for k in envoyes:
                seul = Demande(**{k: getattr(d, k)})
                if renvoyee(s, seul, cibles) is False:
                    c["indexation"].append(k)
            c["indexation"].sort()
    c["classement"] = issue == "enfouie"
    return c


def interroger(nom, oeuvres, journal, rejouer):
    s, lignes = SOURCES[nom](Memoire(journal / nom, rejouer)), []
    for o in oeuvres:
        cibles = o["cibles"][nom]
        brutes = [s.notice(i) for i in cibles]
        if not all(isinstance(n, Notice) for n in brutes):
            raise SystemExit(f"notice illisible pour {o['oeuvre']} : {nom} ; relancer")
        notices = [lire_notice(nom, n.brut) for n in brutes]
        for f in FORMULATIONS:
            for version, d in zip(("naïve", "traduite"), demandes(o, f), strict=True):
                r = s.chercher(d)
                x = dict(oeuvre=o["oeuvre"], source=nom, formulation=f, version=version, demande={k: v for k, v in d.criteres().items()})
                if isinstance(r, Panne):
                    lignes.append(x | dict(issue="indéterminée", issue_liste="indéterminée", motif=r.motif))
                    continue
                if isinstance(r, Reponse):
                    vue = any(y.id in cibles for y in r.resultats)
                    loin = True if vue else False if r.complete else renvoyee(s, d, cibles)
                    liste, rang = juger(r, 10, cibles, loin)
                    liste50, _ = juger(r, 50, cibles, loin)
                    x |= dict(total=r.total, ordre=r.ordre, rang=rang, issue_liste=liste, issue_liste_50=liste50, url=r.urls[0])
                    perdu = bool(r.non_traduits)
                else:  # refus, ou rien à envoyer
                    x |= dict(total=None, issue_liste="indemandable", issue_liste_50="indemandable", motif=getattr(r, "motif", "rien à envoyer"))
                    liste, perdu = "indemandable", True
                x["issue"] = "indemandable" if perdu and liste not in ("trouvée", "indéterminée") else liste
                if x["issue"] not in ("trouvée", "indéterminée"):
                    # Le texte naïf du programme (« graveur estampe ») est en français ; le numéro de Bartsch n'a pas de langue.
                    langue = f[-2:] if f.endswith(("-fr", "-en")) else "fr" if f == "programme" and version == "naïve" else None
                    x["controles"] = controles(s, d, version == "naïve", langue, r, liste, cibles, notices)
                lignes.append(x)
        print(nom, o["oeuvre"], flush=True)
    return lignes


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("journal", type=pathlib.Path)
    p.add_argument("--rejouer", action="store_true")
    p.add_argument("--sources", default=",".join(SOURCES))
    p.add_argument("--oeuvres", type=int)
    a = p.parse_args()
    oeuvres = json.loads((ICI / "demandes.json").read_text(encoding="utf-8"))[: a.oeuvres]
    noms = a.sources.split(",")
    with ThreadPoolExecutor(len(noms)) as ex:
        tout = [x for l in ex.map(lambda n: interroger(n, oeuvres, a.journal, a.rejouer), noms) for x in l]
    if not a.oeuvres and len(noms) == len(SOURCES):
        (ICI / "donnees").mkdir(exist_ok=True)
        (ICI / "donnees/issues.json").write_text("[\n" + ",\n".join(json.dumps(x, ensure_ascii=False) for x in tout) + "\n]\n", encoding="utf-8")
    print(len(tout), "demandes ;", sum(x["issue"] == "indéterminée" for x in tout), "indéterminées")
