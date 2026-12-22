"""Tirage reproductible des candidats : python3 tirage.py <dossier moisson OAI> <MetObjects.csv>  ->  donnees/candidats.json"""
import collections, csv, glob, html, json, pathlib, random, re, sys, unicodedata

def cle(n):
    n = "".join(c for c in unicodedata.normalize("NFKD", n) if not unicodedata.combining(c)).lower()
    return " ".join(re.findall(r"[a-z]+", re.sub(r"\([^)]*\)", " ", n)))

def notices(dossier):
    for f in glob.glob(f"{dossier}/*.xml"):
        for r in open(f, encoding="utf-8").read().split("<record>")[1:]:
            if "<edm:ProvidedCHO" not in r: continue
            o = r.split("<edm:ProvidedCHO")[1].split("</edm:ProvidedCHO")[0]
            ag = {m[1]: m[2] for m in re.finditer(r'<edm:Agent rdf:about="([^"]+)">(.*?)</edm:Agent>', r, re.S)}
            lire = lambda t, s=o: [html.unescape(x).strip() for x in re.findall(rf"<{t}[^>]*>([^<]+)<", s) if x.strip()]
            c = re.search(r'<dc:creator rdf:resource="([^"]+)"', o)
            nom = lire("skos:prefLabel", ag.get(c[1], "")) if c else []
            img = re.search(r'isShownBy rdf:resource="([^"]+)"', r)
            yield dict(id=re.search(r'rdf:about="[^"]*/(\d+)"', o)[1], inv=lire("dc:identifier"), titres=lire("dc:title") + lire("dcterms:alternative"),
                       artiste=nom[0] if nom else "", date=lire("dcterms:created")[:1], refs=lire("dcterms:isReferencedBy"),
                       dim=lire("dcterms:extent"), technique=re.findall(r'edmfp:technique rdf:resource="[^"]*/(\d+)"', o), image=img[1] if img else "")

if __name__ == "__main__":
    N = list(notices(sys.argv[1]))
    met = collections.defaultdict(list)
    csv.field_size_limit(10**9)
    for x in csv.DictReader(open(sys.argv[2], encoding="utf-8-sig")):
        if x["Department"] == "Drawings and Prints" and "Print" in x["Classification"] + x["Object Name"]:
            for n in {cle(a) for a in x["Artist Display Name"].split("|")}:
                met[n].append([x["Object ID"], x["Title"], x["Object Date"], x["Medium"], x["Dimensions"][:80], x["Artist Role"], x["Object Wikidata URL"]])
    oeuvres = collections.defaultdict(lambda: collections.defaultdict(list))
    avec = 0
    for n in N:
        b = [m[1] for r in n["refs"] if (m := re.fullmatch(r"Bartsch (\d+)(?:-?\(?[a-z]\)?)?(?:\(\d+\))?", r))]
        avec += bool(b)
        if b and n["artiste"]: oeuvres[n["artiste"]][b[0]].append(n)
    ok = sorted(a for a in oeuvres if len(oeuvres[a]) >= 10 and len(met[cle(a)]) >= 10)
    print(len(N), "notices ;", avec, "avec Bartsch ;", len(oeuvres), "artistes ; éligibles :", [(a, len(oeuvres[a]), len(met[cle(a)])) for a in ok])
    alea = random.Random(20261222)
    tires = alea.sample(ok, min(6, len(ok)))
    sortie = []
    reste = [a for a in ok if a not in tires and a != "anonymous"]
    for a in tires:
        nums = sorted(oeuvres[a], key=int); alea.shuffle(nums)
        sortie.append(dict(artiste=a, numeros=[dict(bartsch=k, rijksmuseum=oeuvres[a][k]) for k in nums[:12]], met=len(met[cle(a)])))
        if a == "anonymous":  # écart au protocole : oublié dans les règles ; remplacé par un artiste tiré à la suite
            sortie.pop(); tires.append(alea.choice(reste)); continue
        print("\n#", a)
        for k in nums[:8]: print("  B.", k, "|", oeuvres[a][k][0]["titres"][:2], oeuvres[a][k][0]["date"], len(oeuvres[a][k]), "épreuve(s)")
    d = pathlib.Path(__file__).parent / "donnees"; d.mkdir(exist_ok=True)
    json.dump(sortie, open(d / "candidats.json", "w"), ensure_ascii=False, indent=1)
    json.dump({a: met[cle(a)] for a in tires if a != "anonymous"}, open(d / "met_artistes.json", "w"), ensure_ascii=False)
