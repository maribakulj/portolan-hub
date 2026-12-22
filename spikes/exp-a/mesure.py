"""Décisions, transitions et comparaison aux deux concurrents. Lecture seule, hors ligne."""
import collections, json, sys
from notices import *

GRAVEUR = {"0410"}
CREATION = {"0070", "0312", "0410", "0440", "0480", "0522", "0BE0"}
LIB = {"0070": "auteur du texte", "0312": "dessinateur du modele", "0410": "graveur", "0440": "illustrateur",
       "0480": "lithographe", "0522": "peintre du modele", "0BE0": "createur de l estampe"}
MODS = "{http://www.loc.gov/mods/v3}"
APPUI, REFUT, INDET, CONFL = "appuyé", "réfuté", "indéterminé", "conflit"


def lib(role):  # « Illustrateur / Illustratrice », « Graveur (Manifestation) » -> libellé de base
    return cle(re.split(r" / | \(", role)[0])


def intervalle(s):
    """(début, fin) d'une date de publication, ou None. « ca » élargit de 5 ans (choix d'implémentation)."""
    a = re.findall(r"\b(\d{4}|\d{3}[.?-]|\d{2}\.\.)(?!\d)", s)
    if not a:
        return None
    bornes = [(int(re.sub(r"\D", "0", x)), int(re.sub(r"\D", "9", x))) for x in a]
    e = 5 if re.search(r"\b(ca|vers|circa)\b", s) else 0
    return min(b[0] for b in bornes) - e, max(b[1] for b in bornes) + e


def etat_date(dates):
    pour = contre = False
    for d in dates:
        i = intervalle(d)
        if i:
            pour |= i[1] < 1800
            contre |= i[0] >= 1800
    return {(1, 0): APPUI, (0, 1): REFUT, (0, 0): INDET, (1, 1): CONFL}[pour, contre]


def lire(rep, r, p):
    """Notice -> ({clé d'agent: [(type explicite, {rôles})]}, dates, dates typées ?)"""
    A = collections.defaultdict(list)
    if rep == "A0":
        rec = ET.fromstring(r["intermarc"])
        for tag, nom, codes in agents_im(rec):
            A[cle(nom)].append((tag, set(codes)))
        return A, [v for t, s in champs(rec) if t == "260" for c, v in s if c == "d"], True
    rac = ET.fromstring(r["dc"] if rep == "V1" else p[rep]["sortie"])
    if rep == "V3":
        for n in rac.iter(f"{MODS}namePart"):
            nom, roles = agent_dc(n.text)
            A[cle(nom)].append(("name", {lib(x) for x in roles}))
        return A, [e.text for e in rac.iter(f"{MODS}dateIssued")], True
    for e in rac.iter():
        if local(e) in ("creator", "contributor") and e.text:
            nom, roles = agent_dc(e.text)
            A[cle(nom)].append((local(e), {lib(x) for x in roles}))
    return A, [e.text for e in rac.iter(f"{DC}date") if e.text], False


def decider(q, rep, regle, lu, agent):
    A, dates, typee = lu
    if q == "Q3":
        return etat_date(dates) if typee or regle == "L" else INDET
    for genre, roles in A.get(agent, []):
        if rep == "A0":
            if roles & (GRAVEUR if q == "Q1" else CREATION):
                return APPUI
        else:
            if q == "Q2" and genre == "creator":
                return APPUI
            if regle == "L" and roles & ({"graveur"} if q == "Q1" else set(LIB.values())):
                return APPUI
    return INDET


def oracle():
    t = [(agent_dc("Bonneville, François (17..-18.. ; graveur). Illustrateur"), ("Bonneville, François", ["Illustrateur"])),
         (agent_dc("Goetz, Henri (1909-1989). Illustrateur. Graveur"), ("Goetz, Henri", ["Illustrateur", "Graveur"])),
         (agent_dc("Hugnet, Georges"), ("Hugnet, Georges", [])), (agent_dc("Paquien, Ch."), ("Paquien, Ch.", [])),
         (agent_dc("Fortier. Graveur"), ("Fortier", ["Graveur"])), (lib("Graveur (Manifestation)"), "graveur"),
         (intervalle("[1802]"), (1802, 1802)), (intervalle("ca 1701-1750"), (1696, 1755)), (intervalle("17.."), (1700, 1799)),
         (etat_date(["1797"]), APPUI), (etat_date(["1802"]), REFUT), (etat_date(["ca 1798"]), INDET),
         (etat_date(["s.d."]), INDET), (etat_date(["1790", "1810"]), CONFL),
         (decider("Q1", "V1", "L", ({"b": [("creator", {"illustrateur"})]}, [], False), "b"), INDET),
         (decider("Q1", "V1", "E", ({"b": [("creator", {"graveur"})]}, [], False), "b"), INDET),
         (decider("Q2", "V1", "E", ({"b": [("contributor", {"graveur"})]}, [], False), "b"), INDET),
         (decider("Q3", "V1", "E", ({}, ["1797"], False), None), INDET)]
    for i, (a, b) in enumerate(t):
        assert a == b, (i, a, b)


def main(corpus="donnees/corpus.json", palomar="donnees/palomar.json", sortie="donnees/decisions.json", exclure=None):
    oracle()
    notices, P = json.load(open(corpus))["notices"], {x["ark"]: x for x in json.load(open(palomar))}
    lignes = []
    for r in notices:
        p = P[r["ark"]]
        lu = {v: lire(v, r, p) for v in ("A0", "V1", "V2", "V3")}
        texte = {"V1": cle(" ".join(ET.fromstring(r["dc"]).itertext())), **{v: cle(re.sub("<[^>]*>", " ", p[v]["sortie"])) for v in ("V2", "V3")}}
        pertes = {v: {x["champ"].lstrip(":") for x in p[v]["pertes"]} for v in ("V2", "V3")}
        cibles = [(q, a) for q in ("Q1", "Q2") for a in sorted(set(lu["A0"][0]) | set(lu["V1"][0]))] + [("Q3", None)]
        for q, a in cibles:
            a0 = decider(q, "A0", "E", lu["A0"], a)
            for v in ("V1", "V2", "V3"):
                # concurrents : True = « conservé », None = pas de rapport
                if q == "Q3":
                    diff = any(y in texte[v].split() for d in lu["A0"][1] for y in re.findall(r"\d{4}", d))
                    source, pivot = {"intermarc/f260_d"}, "canon/date"
                else:
                    voulus = GRAVEUR if q == "Q1" else CREATION
                    preuves = [(t, c & voulus) for t, c in lu["A0"][0].get(a, []) if c & voulus]
                    diff = bool(a) and f" {a} " in f" {texte[v]} " and any(LIB[c] in texte[v] for _, cs in preuves for c in cs)
                    source, pivot = {f"intermarc/f{t}_4" for t, _ in preuves}, "canon/agent"
                rapport = None if v == "V1" else not (source & pertes["V2"]) if v == "V2" else pivot not in pertes["V3"]
                for regle in "EL":
                    lignes.append(dict(ark=r["ark"], strate=r["strate"], q=q, agent=a, v=v, regle=regle, a0=a0,
                                       etat=decider(q, v, regle, lu[v], a), diff=diff, rapport=rapport,
                                       present=a in lu[v][0] if a else None))
    json.dump(lignes, open(sortie, "w"), ensure_ascii=False, indent=0)
    if exclure:
        lignes = [l for l in lignes if not (l["agent"] or "").startswith(exclure)]
    print("Q  V  règle | tranchées A0 conservées | erreurs: rapport  diff  les-deux (dont dues à E) | appuis apparus | transitions")
    for q in ("Q1", "Q2", "Q3"):
        for v in ("V1", "V2", "V3"):
            for g in "EL":
                L = [l for l in lignes if (l["q"], l["v"], l["regle"]) == (q, v, g)]
                D = [l for l in L if l["a0"] in (APPUI, REFUT)]
                garde = lambda l: l["etat"] == l["a0"]
                faux = lambda l, c: l[c] is not None and l[c] != garde(l)
                tous = [l for l in D if faux(l, "diff") and (l["rapport"] is None or faux(l, "rapport"))]
                autre = {(l["ark"], l["agent"]): l for l in lignes if (l["q"], l["v"], l["regle"]) == (q, v, "L")}
                due_E = sum(g == "E" and not garde(l) and garde(autre[l["ark"], l["agent"]]) for l in tous)
                app = [l for l in L if l["a0"] == INDET and l["etat"] != INDET]
                rap = "  —" if v == "V1" else f"{sum(faux(l,'rapport') for l in D):3}"
                tr = collections.Counter(f"{l['a0'][:3]}→{l['etat'][:3]}" for l in L)
                print(f"{q} {v} {g} | {len(D):3} {sum(map(garde, D)):3} | {rap} {sum(faux(l,'diff') for l in D):3} {len(tous):3} ({due_E}) | {len(app)} | {dict(tr)}")
    print("\nCas à relire (règle L : perdu ou apparu contre l'avis du diff)")
    for l in lignes:
        if l["regle"] == "L" and ((l["a0"] in (APPUI, REFUT) and l["etat"] != l["a0"] and l["diff"]) or (l["a0"] == INDET and l["etat"] != INDET)):
            print(" ", l["ark"][-11:], l["q"], l["v"], l["agent"], l["a0"], "→", l["etat"], "| diff", l["diff"], "| rapport", l["rapport"])


if __name__ == "__main__":
    main(*sys.argv[1:4], exclure=sys.argv[4] if len(sys.argv) > 4 else None)
