"""Accès SRU BnF et lecture INTERMARC / Dublin Core. Bibliothèque standard seule."""
import re, time, unicodedata, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

SRU = "https://catalogue.bnf.fr/api/SRU"
SRW = "{http://www.loc.gov/zing/srw/}"
DC = "{http://purl.org/dc/elements/1.1/}"
AGENTS_IM = re.compile(r"^(1[01]\d|7[0-3]\d)$")   # vedettes d'agent INTERMARC, principales et secondaires

ET.register_namespace("mxc", "info:lc/xmlns/marcxchange-v2")
ET.register_namespace("dc", DC[1:-1])
ET.register_namespace("oai_dc", "http://www.openarchives.org/OAI/2.0/oai_dc/")


def sru(requete, schema, debut, nombre):
    q = urllib.parse.urlencode(dict(version="1.2", operation="searchRetrieve", query=requete,
                                    recordSchema=schema, startRecord=debut, maximumRecords=nombre))
    for essai in range(3):
        try:
            with urllib.request.urlopen(f"{SRU}?{q}", timeout=40) as r:
                racine = ET.fromstring(r.read())
            break
        except (OSError, ET.ParseError):
            if essai == 2:
                raise
            time.sleep(3)
    sortie = {}
    for rec in racine.iter(f"{SRW}record"):
        ident = rec.findtext(f"{SRW}recordIdentifier")
        donnee = rec.find(f"{SRW}recordData")
        if ident and donnee is not None and len(donnee):
            sortie[ident.strip()] = donnee[0]
    return sortie


def local(e):
    return e.tag.rsplit("}", 1)[-1]


def champs(rec):
    """[(étiquette, [(code, texte)])] des datafields d'une notice MARCXChange."""
    return [(d.get("tag"), [(s.get("code"), (s.text or "").strip()) for s in d if local(s) == "subfield"])
            for d in rec.iter() if local(d) == "datafield"]


def cle(nom):
    """Clé de comparaison d'un nom « Nom, Prénom » : sans accents, casse ni ponctuation."""
    n = unicodedata.normalize("NFKD", nom)
    n = "".join(c for c in n if not unicodedata.combining(c)).lower()
    return " ".join(re.findall(r"[a-z0-9]+", n))


def agents_im(rec):
    """[(étiquette, nom, [codes de rôle])] ; le nom est $a, $m comme dans la vedette."""
    res = []
    for tag, sf in champs(rec):
        if AGENTS_IM.match(tag):
            a = next((v for c, v in sf if c == "a"), None)
            m = next((v for c, v in sf if c == "m"), None)
            if a:
                res.append((tag, f"{a}, {m}" if m else a, [v for c, v in sf if c == "4"]))
    return res


def agent_dc(chaine):
    """(nom, [libellés de rôle]) d'une chaîne « Nom, Prénom (dates ; qualif). Rôle. Rôle »."""
    s = " ".join(chaine.split())
    i = s.rfind("). ")
    if i >= 0:
        nom, roles = s[:i], s[i + 3:]
        nom = nom[:nom.rfind("(")] if "(" in nom else nom
        return nom.strip(), [r.strip() for r in roles.split(". ") if r.strip()]
    if s.endswith(")"):
        return s[:s.rfind("(")].strip(), []
    if ". " in s:
        nom, _, roles = s.partition(". ")
        # « Bonnard, J. » : une initiale n'est pas suivie d'un rôle
        if len(nom.split()[-1]) > 1:
            return nom.strip(), [r.strip() for r in roles.split(". ") if r.strip()]
    return s, []
