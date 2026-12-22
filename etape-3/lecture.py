"""Fiches des échecs à lire, et réunion des deux lectures.
uv run python etape-3/lecture.py fiches JOURNAL DOSSIER   ->  DOSSIER/lot-N.txt (aveugles) et DOSSIER/cles.json
uv run python etape-3/lecture.py reunir DOSSIER           ->  donnees/lecture.json <- DOSSIER/{a,b}-*.json : {"F001": "vocabulaire", …}
Une fiche montre la notice, les demandes et les mots absents ; ni la source, ni les hypothèses. Un désaccord vaut « description »."""

import collections
import json
import pathlib
import random
import sys

ICI = pathlib.Path(__file__).parent
sys.path[:0] = [str(ICI), str(ICI.parent / "etape-2")]
import bilan  # noqa: E402

LOTS = 4


def texte(nom, brut):
    from mesure import lire_notice

    if nom != "bnf":  # une ligne par chaîne distincte, dans l'ordre
        from pilote import chaines

        cles = None if nom == "met" else {"content", "@value", "_label"}
        return " | ".join(dict.fromkeys(" ".join(c.split()) for c in chaines(json.loads(brut), cles) if c.strip()))
    return lire_notice(nom, brut)[0]


def fiches(journal, dossier):
    from pilote import Memoire

    from portolan import SOURCES

    oeuvres = {o["oeuvre"]: o for o in bilan.charger("../demandes.json")}
    cas = collections.defaultdict(set)
    for x in bilan.charger("issues.json"):
        c = x.get("controles")
        if c and not bilan.reussie(x) and c["absents"] and not c["langue"]:
            cas[x["source"], x["oeuvre"], " ".join(c["absents"])].add(
                " ; ".join(f"{k} : {v}" for k, v in x["demande"].items() if k != "periode")
            )
    groupes = collections.defaultdict(list)
    for (s, o, m), d in sorted(cas.items()):
        groupes[s, o].append((m, sorted(d)))
    ordre = sorted(groupes)
    random.Random(20261222).shuffle(ordre)
    dossier.mkdir(parents=True, exist_ok=True)
    cles, lots, n = {}, [[] for _ in range(LOTS)], 0
    sources = {s: SOURCES[s](Memoire(journal / s, True)) for s in SOURCES}
    for i, (s, o) in enumerate(ordre):
        bloc = ["=" * 100, "NOTICES de la même œuvre :"]
        vus = dict.fromkeys(texte(s, sources[s].notice(c).brut) for c in oeuvres[o]["cibles"][s])
        bloc += [f"  ({j}) {t}" for j, t in enumerate(vus, 1)]
        for m, d in groupes[s, o]:
            n += 1
            cles[f"F{n:03}"] = [s, o, m]
            bloc += [f"\nFICHE F{n:03}", *(f"  demande — {y}" for y in d), f"  mots absents : {m}"]
        lots[i % LOTS].append("\n".join(bloc))
    for i, li in enumerate(lots, 1):
        (dossier / f"lot-{i}.txt").write_text("\n\n".join(li) + "\n", encoding="utf-8")
    (dossier / "cles.json").write_text(json.dumps(cles, ensure_ascii=False, indent=0), encoding="utf-8")
    print(n, "fiches ;", len(ordre), "groupes")


def reunir(dossier):
    cles = json.loads((dossier / "cles.json").read_text(encoding="utf-8"))
    a, b = ({k: v for f in sorted(dossier.glob(f"{x}-*.json")) for k, v in json.loads(f.read_text(encoding="utf-8")).items()} for x in "ab")
    for nom, y in (("a", a), ("b", b)):
        if set(y) != set(cles) or set(y.values()) - {"vocabulaire", "description"}:
            sys.exit(f"lecteur {nom} : manquent {sorted(set(cles) - set(y))[:9]}, en trop {sorted(set(y) - set(cles))[:9]}")
    li = [
        dict(source=s, oeuvre=o, absents=m.split(), a=a[k], b=b[k], verdict=a[k] if a[k] == b[k] else "description")
        for k, (s, o, m) in cles.items()
    ]
    (ICI / "donnees/lecture.json").write_text("[\n" + ",\n".join(json.dumps(x, ensure_ascii=False) for x in li) + "\n]\n", encoding="utf-8")
    n, accord = len(li), sum(x["a"] == x["b"] for x in li) / len(li)
    hasard = sum(sum(x["a"] == v for x in li) * sum(x["b"] == v for x in li) for v in ("vocabulaire", "description")) / n**2
    print(
        n,
        f"fiches ; accord {accord:.0%} ; kappa {(accord - hasard) / (1 - hasard):.2f} ;",
        collections.Counter((x["a"], x["b"]) for x in li),
    )


if __name__ == "__main__":
    if sys.argv[1] == "fiches":
        fiches(pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3]))
    else:
        reunir(pathlib.Path(sys.argv[2]))
