"""Étape 3 : uv run python etape-3/mesure.py JOURNAL [--rejouer] [--sources bnf,met] [--oeuvres N]
Même mécanique que le pilote (etape-2/pilote.py), avec le néerlandais, deux numéros possibles et des rôles selon la technique.
Relancé, il ne redemande que ce qui manque au journal ou s'est soldé par une panne. Écrit donnees/issues.json (sauf avec --oeuvres)."""

import argparse
import json
import pathlib
import sys
from concurrent.futures import ThreadPoolExecutor

ICI = pathlib.Path(__file__).parent
sys.path.insert(0, str(ICI.parent / "etape-2"))
import pilote  # noqa: E402
from pilote import EN, NL, Memoire, controles, juger, renvoyee  # noqa: E402

from portolan import SOURCES, Demande, Notice, Panne, Reponse  # noqa: E402

pilote.VIDES |= set("het een van der den op met aan bij die zijn haar naar en is at to on her his".split())
LANGUES = ("fr", "en", "nl")
DESIGNENT = {"titre", "sujet", "reference"}  # critères qui désignent l'œuvre, par opposition au rôle ou au type
FORMULATIONS = (*(f"public-{x}" for x in LANGUES), "specialiste", "specialiste-premier", *(f"histoire-{x}" for x in LANGUES), "programme")
METIER = {
    "graveur": dict(fr="graveur", en="engraver", nl="graveur"),
    "lithographe": dict(fr="lithographe", en="lithographer", nl="lithograaf"),
}


RYTHMES = {"met": 2.0, "rijksmuseum": 0.5}  # le Met a bloqué à 0,2 s ; la BnF garde le sien, 1,5 s


def bloque(r):
    """Un blocage arrête la source : on ralentit et on reprend plus tard, on n'insiste pas."""
    if isinstance(r, Panne) and r.motif.startswith(("HTTP 403", "HTTP 401", "HTTP 407")):
        raise SystemExit(f"{r.source} bloque : {r.motif[:60]} ; attendre avant de relancer")
    return r


def lire_notice(nom, brut):
    """Comme au pilote, mais tout titre du Rijksmuseum compte pour sa langue, pas seulement le titre préféré."""
    texte, langues = pilote.lire_notice(nom, brut)
    if nom == "rijksmuseum":
        titres = json.dumps([x.get("language", []) for x in json.loads(brut)["identified_by"] if x["type"] == "Name"])
        langues = {c for c, aat in (("nl", NL), ("en", EN)) if aat in titres}
    return texte, langues


def demandes(o, f):
    """(naïve, traduite) pour une œuvre et une formulation ; None si la formulation n'a pas lieu d'être."""
    langue = f[-2:]
    if f.startswith("public"):
        a, t = o["artiste"][langue], o["titre"][langue]
        return Demande(texte=f"{a} {t}"), Demande(titre=t, artiste=a)
    a, periode = o["artiste"]["en"], tuple(o["periode"])
    if f.startswith("specialiste"):
        r = o["reference" if f == "specialiste" else "reference_premiere"]
        return (Demande(texte=f"{a} {r}"), Demande(artiste=a, reference=r)) if r else None
    if f.startswith("histoire"):
        s = o["sujet"][langue]
        return Demande(texte=f"{s} {METIER[o['role']][langue]}"), Demande(sujet=s, role=o["role"], periode=periode)
    return Demande(texte=f"{a} {o['role']} estampe"), Demande(artiste=a, role=o["role"], periode=periode, type="estampe")


def interroger(nom, oeuvres, journal, rejouer):
    s, lignes = SOURCES[nom](Memoire(journal / nom, rejouer)), []
    s.intervalle = RYTHMES.get(nom, s.intervalle)
    for o in oeuvres:
        cibles = o["cibles"][nom]
        brutes = [bloque(s.notice(i)) for i in cibles]
        if not all(isinstance(n, Notice) for n in brutes):
            raise SystemExit(f"notice illisible pour {o['oeuvre']} : {nom} ; relancer")
        notices = [lire_notice(nom, n.brut) for n in brutes]
        for f in FORMULATIONS:
            for version, d in zip(("naïve", "traduite"), demandes(o, f) or (), strict=False):
                r = bloque(s.chercher(d))
                x = dict(oeuvre=o["oeuvre"], voie=o["voie"], source=nom, formulation=f, version=version, demande=d.criteres())
                if isinstance(r, Panne):
                    lignes.append(x | dict(issue="indéterminée", issue_liste="indéterminée", issue_liste_50="indéterminée", motif=r.motif))
                    continue
                if isinstance(r, Reponse):
                    vue = any(y.id in cibles for y in r.resultats)
                    loin = True if vue else False if r.complete else renvoyee(s, d, cibles)
                    liste, rang = juger(r, 10, cibles, loin)
                    x |= dict(
                        total=r.total,
                        ordre=r.ordre,
                        rang=rang,
                        issue_liste=liste,
                        issue_liste_50=juger(r, 50, cibles, loin)[0],
                        url=r.urls[0],
                        perdus=[n.critere for n in r.non_traduits],
                    )
                else:  # refus, ou rien à envoyer
                    x |= dict(
                        total=None, issue_liste="indemandable", issue_liste_50="indemandable", motif=getattr(r, "motif", "rien à envoyer")
                    )
                    liste = "indemandable"
                x["issue"] = "indemandable" if liste != "trouvée" and DESIGNENT & set(x.get("perdus", ())) else liste
                if liste not in ("trouvée", "indéterminée"):
                    langue = f[-2:] if f[-2:] in LANGUES and "-" in f else "fr" if f == "programme" and version == "naïve" else None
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
        tout = [x for li in ex.map(lambda n: interroger(n, oeuvres, a.journal, a.rejouer), noms) for x in li]
    if not a.oeuvres and len(noms) == len(SOURCES):
        (ICI / "donnees/issues.json").write_text(
            "[\n" + ",\n".join(json.dumps(x, ensure_ascii=False) for x in tout) + "\n]\n", encoding="utf-8"
        )
    print(len(tout), "demandes ;", sum(x["issue"] == "indéterminée" for x in tout), "indéterminées")
