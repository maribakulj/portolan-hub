"""Résultats de l'étape 3 : python3 etape-3/bilan.py  ->  donnees/bilan.md et donnees/bilan.json. Sans dépendance ; graine fixe.
Suit PROTOCOLE.md. La lecture à la main vient de donnees/lecture.json (deux lecteurs ; un désaccord vaut « description »)."""

import collections
import json
import pathlib
import random

ICI = pathlib.Path(__file__).parent
SOURCES = ("bnf", "rijksmuseum", "met")
PROPRE = dict(bnf="fr", rijksmuseum="nl", met="en")
LANGUES = ("fr", "en", "nl")
VERSIONS = ("naïve", "traduite")
USAGES = ("public", "specialiste", "histoire", "programme")
NOMS = dict(public="grand public", specialiste="spécialiste (voie B)", histoire="historien de l'art", programme="programme (liste entière)")
FORMULATIONS = (*(f"public-{x}" for x in LANGUES), "specialiste", *(f"histoire-{x}" for x in LANGUES), "programme")
CAUSES = ("critère", "langue", "vocabulaire", "description", "indexation", "classement", "sans cause")
DESIGNENT = {"titre", "sujet", "reference", "texte", "demande refusée"}
TIRAGES, GRAINE = 10_000, 20261222


def charger(nom, defaut=None):
    f = ICI / "donnees" / nom
    return json.loads(f.read_text(encoding="utf-8")) if f.is_file() else defaut


LECTURE = {(r["source"], r["oeuvre"], " ".join(r["absents"])): r["verdict"] for r in charger("lecture.json", [])}


def reussie(x, seuil="issue_liste"):
    """L'usage programme se juge sur la présence dans la liste entière que la source permet d'atteindre."""
    return x[seuil] == "trouvée" or x["formulation"] == "programme" and x[seuil] == "enfouie"


def cause(x):
    c, enfouie = x["controles"], x["issue_liste"] == "enfouie"
    perdus = set(c["critere"])
    if perdus & {"texte", "demande refusée"} or enfouie and perdus & DESIGNENT:
        return "critère"
    if c["absents"]:
        return "langue" if c["langue"] else LECTURE.get((x["source"], x["oeuvre"], " ".join(c["absents"])), "sans cause")
    return "indexation" if c["indexation"] else "classement" if enfouie else "sans cause"


def signes(x):
    c = x["controles"]
    return sum(map(bool, (c["critere"], c["absents"], c["indexation"], c["classement"])))


def usage(x):
    return x["formulation"].split("-")[0]


def propre(x):
    f = x["formulation"]
    return "-" not in f or f.endswith("-" + PROPRE[x["source"]])


# --- rééchantillonnage : l'œuvre est l'unité, tirée séparément dans chaque voie ---------------------------------------
def tirages(oeuvres):
    alea, voies = random.Random(GRAINE), [[o for o in oeuvres if o[0] == v] for v in "AB"]
    for _ in range(TIRAGES):
        yield collections.Counter(o for v in voies for o in alea.choices(v, k=len(v)))


def bornes(valeurs):
    v = sorted(x for x in valeurs if x is not None)
    return (v[int(0.025 * len(v))], v[int(0.975 * len(v)) - 1]) if v else (None, None)


def par_oeuvre(lignes, bon):
    """{œuvre: (bons, total)}"""
    t = collections.defaultdict(lambda: [0, 0])
    for x in lignes:
        t[x["oeuvre"]][0] += bool(bon(x))
        t[x["oeuvre"]][1] += 1
    return t


def taux(t, poids=None):
    b = n = 0
    for o, (x, y) in t.items():
        p = 1 if poids is None else poids[o]
        b, n = b + p * x, n + p * y
    return b / n if n else None


def decomposer(m):
    """Part de la source, de l'usage et de leur rencontre dans la variation entre les cases d'un tableau de taux."""
    n, k = len(m), len(m[0])
    g = sum(map(sum, m)) / n / k
    a = [sum(r) / k - g for r in m]
    b = [sum(r[j] for r in m) / n - g for j in range(k)]
    sa, sb = k * sum(x * x for x in a), n * sum(x * x for x in b)
    si = sum((m[i][j] - g - a[i] - b[j]) ** 2 for i in range(n) for j in range(k))
    t = sa + sb + si
    return [x / t for x in (sa, sb, si)] if t else [None] * 3


def pc(x):
    return "–" if x is None else f"{100 * x:.0f} %"


def main():
    L = [x for x in charger("issues.json") if x["issue_liste"] != "indéterminée"]
    tout, L2 = L, [x for x in L if x["formulation"] != "specialiste-premier"]
    trad = {(t["id"], c): t["statut_" + c] for t in charger("traductions.json") for c in ("fr", "nl")}
    W = list(tirages(sorted({x["oeuvre"] for x in L})))
    sortie, texte = {}, []
    dire = texte.append

    def tableau(titre, tete, lignes):
        dire(f"\n### {titre}\n\n| " + " | ".join(tete) + " |\n|" + "---|" * len(tete))
        texte.extend("| " + " | ".join(map(str, li)) + " |" for li in lignes)

    def estime(lignes, bon=reussie):
        t = par_oeuvre(lignes, bon)
        p = taux(t)
        return (
            dict(taux=p, ic=bornes(taux(t, w) for w in W), n=sum(y for _, y in t.values())) if t else dict(taux=None, ic=(None, None), n=0)
        )

    def cellule(e):
        return "–" if e["taux"] is None else f"{pc(e['taux'])} [{pc(e['ic'][0])[:-2]}–{pc(e['ic'][1])[:-2]}]"

    def choisir(s, u, v="traduite", quoi=propre):
        return [
            x
            for x in L2
            if x["source"] == s and usage(x) == u and x["version"] == v and quoi(x) and (u != "specialiste" or x["voie"] == "B")
        ]

    dire("# Étape 3 : tableaux\n\nProduit par `bilan.py`. Entre crochets, intervalle à 95 % par rééchantillonnage des œuvres.")
    dire(f"\n{len(tout)} demandes jugées, {len(charger('issues.json')) - len(tout)} indéterminées.")

    # --- taux ---
    for v in VERSIONS:
        for seuil, n in (("issue_liste", 10), ("issue_liste_50", 50)):
            bon = lambda x, s=seuil: reussie(x, s)  # noqa: E731
            t = {(u, s): estime(choisir(s, u, v), bon) for u in USAGES for s in SOURCES}
            if v == "traduite" and n == 10:
                sortie["principal"] = {f"{u}/{s}": e for (u, s), e in t.items()}
            tableau(
                f"Trouvées à {n}, demande {v}, langue de la source",
                ["usage", *SOURCES],
                [[NOMS[u], *(cellule(t[u, s]) for s in SOURCES)] for u in USAGES],
            )
        etr = lambda x: not propre(x)  # noqa: E731
        tableau(
            f"Trouvées à 10, demande {v}, langues étrangères",
            ["usage", *SOURCES],
            [[NOMS[u], *(cellule(estime(choisir(s, u, v, etr))) for s in SOURCES)] for u in ("public", "histoire")],
        )
    tableau(
        "Trouvées à 10 par formulation et par voie (naïve → traduite)",
        ["formulation", "voie", *SOURCES],
        [
            [
                f,
                w,
                *(
                    " → ".join(
                        pc(
                            taux(
                                par_oeuvre(
                                    [x for x in tout if (x["formulation"], x["voie"], x["source"], x["version"]) == (f, w, s, v)], reussie
                                )
                            )
                        )
                        for v in VERSIONS
                    )
                    for s in SOURCES
                ),
            ]
            for f in (*FORMULATIONS, "specialiste-premier")
            for w in "AB"
            if f != "specialiste-premier" or w == "B"
        ],
    )
    tableau(
        "Grand public traduit, langue de la source : titre usuel ou traduit",
        ["source", "usuel", "traduit"],
        [
            [s, *(cellule(estime([x for x in choisir(s, "public") if trad[x["oeuvre"], PROPRE[s]] == st])) for st in ("usuel", "traduit"))]
            for s in ("bnf", "rijksmuseum")
        ],
    )

    # --- H1 ---
    T = {(u, s): par_oeuvre(choisir(s, u), reussie) for u in USAGES for s in SOURCES}
    R = {k: [taux(t, w) for w in W] for k, t in T.items()}
    ecarts, ordres = {}, {}
    for u in USAGES:
        ordres[u] = [(s, taux(T[u, s])) for s in sorted(SOURCES, key=lambda s: -taux(T[u, s]))]
        for i, a in enumerate(SOURCES):
            for b in SOURCES[i + 1 :]:
                d = [x - y for x, y in zip(R[u, a], R[u, b], strict=True) if x is not None and y is not None]
                ecarts[u, a, b] = (taux(T[u, a]) - taux(T[u, b]), *bornes(d))
    nets = [
        (a, b, u, w) for (u, a, b), e in ecarts.items() for (w, c, d), f in ecarts.items() if (a, b) == (c, d) and e[1] > 0 and f[2] < 0
    ]
    contraires = any(ecarts[u, a, b][0] * ecarts[w, a, b][0] < 0 for u, a, b in ecarts for w in USAGES)
    h1 = "soutenue" if nets else "indécise" if contraires else "réfutée"
    tableau(
        "H1 : écarts entre sources, par usage (points)",
        ["usage", *(f"{a} − {b}" for i, a in enumerate(SOURCES) for b in SOURCES[i + 1 :])],
        [
            [NOMS[u], *(f"{100 * e[0]:+.0f} [{100 * e[1]:+.0f} ; {100 * e[2]:+.0f}]" for (w, _, _), e in ecarts.items() if w == u)]
            for u in USAGES
        ],
    )
    dire(
        f"\n**H1 : {h1}.** Renversements nets : "
        + (" ; ".join(f"{a} devant {b} pour « {u} », derrière pour « {w} »" for a, b, u, w in nets) or "aucun")
        + "."
    )

    # --- décomposition ---
    lignes = []
    for titre, cols in (("3 sources × 4 usages, langue de la source", USAGES), ("3 sources × 8 formulations", FORMULATIONS)):
        cases = [
            [
                par_oeuvre(
                    choisir(s, c)
                    if c in USAGES and cols is USAGES
                    else [
                        x
                        for x in L2
                        if (x["source"], x["formulation"], x["version"]) == (s, c, "traduite") and (c != "specialiste" or x["voie"] == "B")
                    ],
                    reussie,
                )
                for c in cols
            ]
            for s in SOURCES
        ]
        p = decomposer([[taux(t) for t in r] for r in cases])
        tir = [decomposer([[taux(t, w) for t in r] for r in cases]) for w in W]
        ic = [bornes(x[i] for x in tir) for i in range(3)]
        lignes.append([titre, *(f"{pc(a)} [{pc(b)[:-2]}–{pc(c)[:-2]}]" for a, (b, c) in zip(p, ic, strict=True))])
        sortie[titre] = dict(parts=p, ic=ic)
    tableau("D'où vient la variation des taux", ["tableau", "institution", "usage", "rencontre"], lignes)

    # --- causes ---
    E = [x for x in L2 if not reussie(x)]
    for v in VERSIONS:
        n = collections.Counter((x["source"], cause(x)) for x in E if x["version"] == v)
        tableau(
            f"Causes des échecs, demande {v}",
            ["source", *CAUSES, "échecs"],
            [[s, *(n[s, c] for c in CAUSES), sum(n[s, c] for c in CAUSES)] for s in SOURCES]
            + [["ensemble", *(sum(n[s, c] for s in SOURCES) for c in CAUSES), sum(n.values())]],
        )
    sans = [x for x in E if cause(x) == "sans cause"]
    dire(f"\nSans cause : {len(sans)} sur {len(E)}, soit {pc(len(sans) / len(E))}. Arrêt au-delà de 20 %.")
    dire(f"Échecs portant au moins deux signes : {sum(signes(x) > 1 for x in E)} sur {len(E)}.")
    desc, large = {"description"}, {"description", "vocabulaire"}
    P = [x for x in E if x["version"] == "traduite"]
    cas = (
        ("**principal** : traduites, trois langues", P, desc),
        ("vocabulaire compté comme description", P, large),
        ("langue de la source seulement", [x for x in P if propre(x)], desc),
        ("langue de la source, vocabulaire compris", [x for x in P if propre(x)], large),
        ("voie A", [x for x in P if x["voie"] == "A"], desc),
        ("voie B", [x for x in P if x["voie"] == "B"], desc),
        ("demandes naïves", [x for x in E if x["version"] == "naïve"], desc),
    )
    res = [(nom, estime(X, lambda x, k=k: cause(x) in k)) for nom, X, k in cas]
    e = res[0][1]
    h2 = "réfutée" if e["taux"] >= 0.5 else "soutenue" if e["ic"][1] < 0.5 else "indécise"
    tableau("H2 : part de la description dans les échecs", ["calcul", "part", "échecs"], [[nom, cellule(x), x["n"]] for nom, x in res])
    dire(f"\n**H2 : {h2}.**")

    # --- fausses absences ---
    N = [x for x in L2 if x["version"] == "naïve"]
    tableau(
        "Fausses absences d'une fédération naïve (0 résultat pour une œuvre conservée)",
        ["source", "langue de la source", "langues étrangères", "ensemble"],
        [
            [
                s,
                *(
                    cellule(estime([x for x in N if x["source"] == s and k(x)], lambda x: x["total"] == 0))
                    for k in (propre, lambda x: not propre(x), lambda x: True)
                ),
            ]
            for s in SOURCES
        ]
        + [
            [
                "ensemble",
                *(
                    cellule(estime([x for x in N if k(x)], lambda x: x["total"] == 0))
                    for k in (propre, lambda x: not propre(x), lambda x: True)
                ),
            ]
        ],
    )
    n = collections.Counter((x["source"], x["version"], x["issue"]) for x in L2)
    issues = ("trouvée", "enfouie", "introuvable", "indemandable")
    tableau("Issues", ["source", "version", *issues], [[s, v, *(n[s, v, i] for i in issues)] for s in SOURCES for v in VERSIONS])
    ids = [x for x in L2 if x["total"] and x.get("ordre") == "par identifiant"]
    detail = ", ".join(f"{s} {sum(x['source'] == s for x in ids)}" for s in SOURCES)
    dire(f"\nListes rangées par identifiant, jugées sur leur longueur : {len(ids)} ({detail}).")
    # --- hors protocole : décidé après lecture des tableaux ci-dessus ---
    dire("\n## Hors protocole\n\nCalculs ajoutés après avoir vu les tableaux précédents. Ils éclairent, ils ne tranchent rien.")
    Q = [x for x in P if propre(x)]
    n = collections.Counter((usage(x), cause(x)) for x in Q)
    tableau(
        "Causes par usage, demande traduite, langue de la source",
        ["usage", *CAUSES[:-1], "échecs"],
        [[NOMS[u], *(n[u, c] for c in CAUSES[:-1]), sum(n[u, c] for c in CAUSES)] for u in USAGES],
    )

    def ou_numero(x):
        """Le Met ne publie aucun numéro de catalogue : son critère perdu est aussi un silence de la description."""
        return cause(x) == "description" or x["source"] == "met" and usage(x) == "specialiste"

    noms = ("traduites, trois langues", "traduites, langue de la source", "naïves, langue de la source")
    jeux = (P, Q, [x for x in E if x["version"] == "naïve" and propre(x)])
    cas = [
        [nom, cellule(estime(X, ou_numero)), cellule(estime(X, lambda x: ou_numero(x) or cause(x) == "vocabulaire")), len(X)]
        for nom, X in zip(noms, jeux, strict=True)
    ]
    tableau("H2 si les numéros absents du Met comptent comme description", ["échecs", "description", "avec le vocabulaire", "nombre"], cas)
    lignes = []
    for f in ("public-fr", "public-en", "public-nl", "specialiste"):
        t = {
            s: par_oeuvre([x for x in L2 if (x["source"], x["formulation"], x["version"], x["voie"]) == (s, f, "traduite", "B")], reussie)
            for s in SOURCES
        }
        d = bornes(taux(t["bnf"], w) - taux(t["met"], w) for w in W)
        e = taux(t["bnf"]) - taux(t["met"])
        lignes.append([f, *(pc(taux(t[s])) for s in SOURCES), f"{100 * e:+.0f} [{100 * d[0]:+.0f} ; {100 * d[1]:+.0f}]"])
    tableau("Un même lecteur, une même langue : voie B, demande traduite", ["formulation", *SOURCES, "bnf − met"], lignes)
    n = collections.Counter((usage(x), "+".join(x["controles"]["indexation"]), x["source"]) for x in P if cause(x) == "indexation")
    tableau(
        "Échecs d'indexation, demande traduite : critère muet",
        ["source", "usage", "critère", "échecs"],
        [[s, u, k, c] for (u, k, s), c in n.most_common()],
    )
    lignes = []
    for f in FORMULATIONS:
        for v in VERSIONS:
            t = collections.Counter()
            for x in L2:
                if (x["formulation"], x["version"]) == (f, v) and (f != "specialiste" or x["voie"] == "B"):
                    t[x["oeuvre"]] += reussie(x)
            n = collections.Counter(t.values())
            lignes.append([f, v, len(t), *(pc(n[i] / len(t)) for i in range(4))])
    tableau(
        "Une demande, trois institutions qui conservent l'œuvre : combien la rendent", ["formulation", "version", "œuvres", *"0123"], lignes
    )
    lignes = []
    dix = lambda x: x["issue_liste"] == "trouvée"  # noqa: E731
    for titre, cols, bon in (
        ("trois usages, sans le programme", USAGES[:3], reussie),
        ("quatre usages, programme jugé à 10 comme les autres", USAGES, dix),
    ):
        cases = [[par_oeuvre(choisir(s, u), bon) for u in cols] for s in SOURCES]
        p = decomposer([[taux(t) for t in r] for r in cases])
        tir = [decomposer([[taux(t, w) for t in r] for r in cases]) for w in W]
        ic = [bornes(x[i] for x in tir) for i in range(3)]
        devant = sum(x[1] > x[0] for x in tir) / len(tir)
        lignes.append([titre, *(f"{pc(a)} [{pc(b)[:-2]}–{pc(c)[:-2]}]" for a, (b, c) in zip(p, ic, strict=True)), pc(devant)])
    tableau("La décomposition tient-elle sans l'usage programme", ["tableau", "institution", "usage", "rencontre", "usage devant"], lignes)
    refait = {(x["source"], x["oeuvre"], x["formulation"]): x["issue_liste"] for x in charger("noms.json", [])}

    def renommee(x):
        """La même demande, si l'artiste avait été nommé comme le Rijksmuseum l'écrit (Corot et Manet, voir noms.py)."""
        return reussie(x | dict(issue_liste=refait.get((x["source"], x["oeuvre"], x["formulation"]), x["issue_liste"])))

    lignes, nets2 = [], []
    for u in USAGES:
        t = {s: par_oeuvre(choisir(s, u), renommee) for s in SOURCES}
        li = [NOMS[u], *(pc(taux(t[s])) for s in SOURCES)]
        for i, a in enumerate(SOURCES):
            for b in SOURCES[i + 1 :]:
                d, k = bornes(taux(t[a], w) - taux(t[b], w) for w in W), taux(t[a]) - taux(t[b])
                nets2.append((a, b, u, (d[0] > 0) - (d[1] < 0)))
                li.append(f"{100 * k:+.0f} [{100 * d[0]:+.0f} ; {100 * d[1]:+.0f}]")
        lignes.append(li)
    paires = [f"{a} − {b}" for i, a in enumerate(SOURCES) for b in SOURCES[i + 1 :]]
    tableau("H1 si Corot et Manet étaient nommés comme au Rijksmuseum", ["usage", *SOURCES, *paires], lignes)
    renverses = [
        f"{a} devant {b} pour « {u} », derrière pour « {w} »"
        for a, b, u, k in nets2
        for c, e, w, m in nets2
        if (a, b) == (c, e) and k > 0 > m
    ]
    dire("\nRenversements nets avec ces noms : " + (" ; ".join(renverses) or "aucun") + ".")
    sortie |= dict(h1=h1, h2=h2, ordres=ordres, ecarts={"/".join(k): v for k, v in ecarts.items()}, renversements=nets, causes=res)
    (ICI / "donnees/bilan.md").write_text("\n".join(texte) + "\n", encoding="utf-8")
    (ICI / "donnees/bilan.json").write_text(json.dumps(sortie, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    a_lire = {
        (x["source"], x["oeuvre"], " ".join(x["controles"]["absents"]))
        for x in E
        if x["controles"]["absents"] and not x["controles"]["langue"] and cause(x) == "sans cause"
    }
    print("\n".join(texte), f"\n\nÀ lire : {len(a_lire)}")


if __name__ == "__main__":
    main()
