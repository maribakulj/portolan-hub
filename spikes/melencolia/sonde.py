"""Sonde d'illustration : retrouver Melencolia I (Dürer) dans cinq sources, et envoyer un critère qui n'existe pas.

Sortie : (total annoncé, rangs des notices titrées « Melencolia I » et attribuées à Dürer parmi les 100 premières ; 50 pour la BnF).
Met : seul l'objet 336228 est suivi. Rijksmuseum : premiers identifiants, sans vérifier qu'il s'agit d'épreuves."""
import json, re, time, urllib.error, urllib.request, urllib.parse, concurrent.futures as cf
q=urllib.parse.quote
def ouvrir(u, **h):
    """(statut, texte), avec reprises sur coupure ; une panne lève une erreur, elle ne vaut jamais zéro résultat."""
    for i in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-probe", **h}), timeout=28) as r: return r.status, r.read().decode()
        except urllib.error.HTTPError as e:
            if e.code < 429: return e.code, e.read().decode()
            err = e
        except OSError as e: err = e
        time.sleep(1 + 2 * i)
    raise err
def get(u): return ouvrir(u)[1]
T=["Melencolia","La Mélancolie Dürer","Melancholy Dürer","Melancholia Dürer"]
def titres(s,t):
    if s=="met":
        j=json.loads(get("https://collectionapi.metmuseum.org/public/collection/v1.1/search?limit=100&q="+q(t))); ids=j.get("objectIDs") or []
        return j["total"],[i+1 for i,x in enumerate(ids) if x==336228]
    if s=="vam":
        j=json.loads(get("https://api.vam.ac.uk/v2/objects/search?page_size=100&q="+q(t))); L=[x["_primaryTitle"]+" @"+(x.get("_primaryMaker") or {}).get("name","") for x in j["records"]]; n=j["info"]["record_count"]
    elif s=="aic":
        j=json.loads(get("https://api.artic.edu/api/v1/artworks/search?limit=100&fields=title,artist_title&q="+q(t))); L=[x["title"]+" @"+(x.get("artist_title") or "") for x in j["data"]]; n=j["pagination"]["total"]
    elif s=="bnf":
        b=get("https://catalogue.bnf.fr/api/SRU?version=1.2&operation=searchRetrieve&recordSchema=dublincore&maximumRecords=50&query="+q(f'bib.anywhere all "{t}" and bib.doctype any "i"'))
        m=re.search(r"numberOfRecords>(\d+)",b)
        if not m: return b[:120]
        n=int(m[1]); L=[" ".join(re.findall("<dc:title>([^<]*)",x))+" @"+" ".join(re.findall("<dc:creator>([^<]*)",x)) for x in b.split("<srw:recordData>")[1:]]
    else:
        c=json.loads(get("https://data.rijksmuseum.nl/search/collection?"+s[4:]+"="+q(t))); return c["partOf"]["totalItems"],[x["id"][-9:] for x in c["orderedItems"][:4]]
    return n,[i+1 for i,x in enumerate(L) if re.search(r"melencolia i\b.*@.*dürer", x.lower())][:6]
INCONNU = {
    "met": "https://collectionapi.metmuseum.org/public/collection/v1.1/search?limit=1&q=Melencolia&champInexistant=x",
    "vam": "https://api.vam.ac.uk/v2/objects/search?page_size=1&q=Melencolia&champInexistant=x",
    "aic": "https://api.artic.edu/api/v1/artworks/search?limit=1&q=Melencolia&champInexistant=x",
    "bnf": "https://catalogue.bnf.fr/api/SRU?version=1.2&operation=searchRetrieve&query=" + q('bib.inexistant all "x"'),
    "rij": "https://data.rijksmuseum.nl/search/collection?champInexistant=x"}
def brut(u):
    s, b = ouvrir(u)
    m = re.search(r'"(?:total|record_count)": ?\d+|"detail": ?"[^"]*"', b)
    return s, m[0] if m else re.findall(r"numberOfRecords>\d+|info:srw/diagnostic/[\d/]+", b)
K = [(s, t) for s in ("met", "vam", "aic", "bnf", "rij:title", "rij:description") for t in T]
print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
with cf.ThreadPoolExecutor(5) as ex:  # la BnF coupe les appels parallèles : elle passe en série
    F = {k: ex.submit(titres, *k) for k in K if k[0] != "bnf"}
    I = {k: ex.submit(brut, u) for k, u in INCONNU.items() if k != "bnf"}
    B = {k: titres(*k) for k in K if k[0] == "bnf"}
    for k in K: print(*k, "|", B[k] if k in B else F[k].result())
    for k, u in INCONNU.items(): print("critère inexistant", k, "|", brut(u) if k == "bnf" else I[k].result())
# Le Rijksmuseum conserve-t-il une épreuve ? On passe par l'auteur et la date, sans le titre.
def rijks(p):
    ids = [x["id"].split("/")[-1] for x in json.loads(get("https://data.rijksmuseum.nl/search/collection?" + urllib.parse.urlencode(p))).get("orderedItems", [])]
    def noms(i):
        j = json.loads(ouvrir("https://data.rijksmuseum.nl/" + i, Accept="application/ld+json")[1])
        return i, [n.get("content") for n in j.get("identified_by", []) if n.get("content")]
    with cf.ThreadPoolExecutor(5) as ex: return list(ex.map(noms, ids))
for p in ({"creator": "Albrecht Dürer", "type": "print", "creationDate": "1514"}, {"creator": "Albrecht Dürer", "title": "Melancholie"}):
    r = rijks(p)
    print("rijksmuseum", p, "|", len(r), "notices")
    for i, n in r:
        if re.search(r"mel[ae]n", " ".join(map(str, n)), re.I): print("   ", i, n)
# Demande traduite au mieux pour le Rijksmuseum : titre et auteur dans leurs filtres respectifs.
for t in ("Melencolia", "Melencolia I", "Mélancolie", "Melancholy", "Melancholia", "Melancholie"):
    c = json.loads(get("https://data.rijksmuseum.nl/search/collection?" + urllib.parse.urlencode({"title": t, "creator": "Albrecht Dürer"})))
    ids = [x["id"].split("/")[-1] for x in c.get("orderedItems", [])]
    print("rijksmuseum titre + auteur", t, "|", c["partOf"]["totalItems"], "| rangs des épreuves", [i + 1 for i, x in enumerate(ids) if x in ("200122296", "200122297")])
