"""Notices BnF relevées, réduites à ce qui sert à l'appariement."""
import glob, re, sys, pathlib, xml.etree.ElementTree as ET
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "spikes/exp-a"))
from notices import champs, SRW
def lire(dossier, artiste):
    for f in sorted(glob.glob(f"{dossier}/{artiste.replace(' ', '_')}-*.xml")):
        for rec in ET.parse(f).iter(f"{SRW}record"):
            c = champs(rec); val = lambda t, k: [v for tag, sf in c if tag == t for x, v in sf if x == k]
            yield dict(ark=rec.findtext(f"{SRW}recordIdentifier"), titre=" / ".join(val("245", "a")), usage=val("750", "a"), auteurs=val("100", "a") + ["+" + v for v in val("700", "a") + val("720", "a") + val("702","a")],
                       nature=val("245", "e") + val("285", "f") + val("285", "j"), date=val("260", "d"), dim=val("280", "d"), nb=val("280", "a"), refs=val("309", "v") or val("309", "a"), notes=val("300", "a")[:2], recueil=val("450", "t")[:1])
if __name__ == "__main__":
    for a in sys.argv[2:]:
        L = list(lire(sys.argv[1], a)); print("\n##", a, len(L), "notices ; avec référence (309) :", sum(bool(x["refs"]) for x in L))
        for x in L: print(" ", x["ark"][-11:], x["titre"][:80], "|", x["usage"][:1], "|", x["auteurs"][:3], "|", x["nature"][:3], x["date"], x["dim"][:1], x["nb"][:1], "|", x["refs"][:3], "|", x["recueil"])
