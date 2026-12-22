"""Causes et tableaux du pilote : python3 etape-2/bilan.py [donnees/issues.json]  ->  donnees/bilan.md
Deux suites de contrôles : celle du protocole, puis la suite révisée après lecture des résultats (voir RESULTATS.md)."""
import collections
import json
import pathlib
import sys

ICI = pathlib.Path(__file__).parent
FORMULATIONS = ("public-fr", "public-en", "specialiste", "histoire-fr", "histoire-en", "programme")
SOURCES = ("bnf", "rijksmuseum", "met")
VERSIONS = ("naïve", "traduite")
CAUSES = ("critère", "langue", "description", "vocabulaire", "indexation", "classement", "sans cause")
IDENTIFIENT = {"titre", "sujet", "reference", "texte", "demande refusée"}  # critères qui désignent l'œuvre, par opposition au rôle ou au type
LECTURE = json.loads((ICI / "lecture.json").read_text(encoding="utf-8")) if (ICI / "lecture.json").is_file() else []


def lu(x):
    """Ce que la lecture à la main dit des mots absents : « description » ou « vocabulaire ». None : pas encore lu."""
    absents = set(x["controles"]["absents"])
    for r in LECTURE:
        if r["source"] == x["source"] and r["oeuvre"] in ("*", x["oeuvre"]) and set(r["mots"]) & absents:
            return r["verdict"]
    return None


def cause_protocole(x):
    c = x["controles"]
    if c["critere"]:
        return "critère"
    if c["absents"]:
        return "langue" if c["langue"] else "description" if lu(x) == "description" else "sans cause"
    return "indexation" if c["indexation"] else "classement" if c["classement"] else "sans cause"


def cause_revisee(x):
    """Un critère perdu élargit la liste : il explique une œuvre enfouie s'il la désignait, jamais une œuvre absente."""
    c, enfouie = x["controles"], x["issue_liste"] == "enfouie"
    perdus = set(c["critere"])
    if perdus & {"texte", "demande refusée"} or enfouie and perdus & IDENTIFIENT:
        return "critère"
    if c["absents"]:
        return "langue" if c["langue"] else lu(x) or "sans cause"
    return "indexation" if c["indexation"] else "classement" if enfouie else "sans cause"


def signes(x):
    c = x["controles"]
    return sum(map(bool, (c["critere"], c["absents"], c["indexation"], c["classement"])))


def main(entree, sortie):
    L = json.loads(entree.read_text(encoding="utf-8"))
    ou = lambda **k: [x for x in L if all(x[a] == b for a, b in k.items())]
    t = []
    dire = t.append

    def tableau(titre, tete, lignes):
        dire(f"\n### {titre}\n\n| " + " | ".join(tete) + " |\n|" + "---|" * len(tete))
        for l in lignes:
            dire("| " + " | ".join(map(str, l)) + " |")

    dire(f"{len(L)} demandes ; {sum(x['issue'] == 'indéterminée' for x in L)} indéterminées.")
    for cle, titre in (("issue_liste", "Œuvres trouvées sur dix, à 10 résultats (naïve → traduite)"),
                       ("issue_liste_50", "Œuvres trouvées sur dix, à 50 résultats (naïve → traduite)")):
        tableau(titre, ["formulation", *SOURCES],
                [[f, *(" → ".join(str(sum(x[cle] == "trouvée" for x in ou(formulation=f, source=s, version=v))) for v in VERSIONS) for s in SOURCES)]
                 for f in FORMULATIONS])
    issues = ("trouvée", "enfouie", "introuvable", "indemandable", "indéterminée")
    tableau("Issues selon le protocole", ["source", "version", *issues],
            [[s, v, *(sum(x["issue"] == i for x in ou(source=s, version=v)) for i in issues)] for s in SOURCES for v in VERSIONS])
    lignes = []
    for s in SOURCES:
        n = ou(source=s, version="naïve")
        lignes.append([s, len(n), sum(x["total"] == 0 for x in n), sum(x["issue_liste"] == "introuvable" and x["total"] > 0 for x in n)])
    tableau("Demandes naïves : fausses absences", ["source", "demandes", "0 résultat", "des résultats, mais pas l'œuvre"], lignes)
    E = [x for x in L if "controles" in x]
    for f, titre in ((cause_protocole, "suite du protocole"), (cause_revisee, "suite révisée")):
        n = collections.Counter((x["source"], f(x)) for x in E)
        tableau(f"Causes des échecs, {titre}", ["source", *CAUSES, "échecs"],
                [[s, *(n[s, c] for c in CAUSES), sum(n[s, c] for c in CAUSES)] for s in SOURCES]
                + [["ensemble", *(sum(n[s, c] for s in SOURCES) for c in CAUSES), len(E)]])
        sans = sum(f(x) == "sans cause" for x in E)
        dire(f"\nSans cause : {sans} sur {len(E)}, soit {100 * sans / len(E):.0f} %.")
        r = collections.Counter(f(x) for x in E if x["version"] == "traduite")
        dire(f"Demandes traduites seules : {', '.join(f'{c} {r[c]}' for c in CAUSES if r[c])}.")
    dire(f"\nÉchecs avec au moins deux signes à la fois : {sum(signes(x) > 1 for x in E)} sur {len(E)}.")
    dire(f"Échecs dont la cause change d'une suite à l'autre : {sum(cause_protocole(x) != cause_revisee(x) for x in E)}.")
    sortie.write_text("\n".join(t) + "\n", encoding="utf-8")
    print("\n".join(t))
    a_lire = {(x["source"], x["oeuvre"], tuple(x["controles"]["absents"])) for x in E if x["controles"]["absents"] and not x["controles"]["langue"] and not lu(x)}
    if a_lire:
        print("\nÀ LIRE À LA MAIN :", *sorted(a_lire), sep="\n  ")


if __name__ == "__main__":
    e = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ICI / "donnees/issues.json"
    main(e, e.with_name(e.stem.replace("issues", "bilan") + ".md"))
