"""Écrit donnees/oeuvres.json, donnees/bnf.json et RELECTURE.md à partir des candidats retenus après lecture.
python3 dossier.py <relevé BnF> <dossier des images comparées>"""
import json, pathlib, sys
from PIL import Image, ImageDraw
from lire_bnf import lire
from recensement import BNF
D = pathlib.Path(__file__).parent
C = {(x["artiste"], n["bartsch"]): n["rijksmuseum"][0] for x in json.load(open(D / "donnees/candidats.json")) for n in x["numeros"]}
S = {(a, n["bartsch"]): n["rijksmuseum"][0] for a, L in json.load(open(D / "donnees/second_tirage.json")).items() for n in L}
# (artiste, Bartsch, titre courant, tirage, notices BnF, objet Met, article Wikipédia, remarque)
O = [("Martin Schongauer", "4", "La Nativité", 1, ["cb420613947"], 366982, False, ""),
 ("Martin Schongauer", "36", "Saint Jacques le Majeur", 1, ["cb420632170"], 367044, False, ""),
 ("Albrecht Dürer", "57", "Saint Eustache", 2, ["cb420574446", "cb42079019s"], 336232, True, ""),
 ("Marcantonio Raimondi", "389", "La Force", 2, ["cb421233586"], 342638, False, "L'export du Met donne 40,8 × 27,5 cm au lieu de 22 × 11 environ. L'image est la bonne planche ; « B. 389 » est annoté dessous."),
 ("Martin Schongauer", "105", "Homme sauvage tenant deux écus, au lièvre et à la tête de Maure", 2, ["cb42073186r"], 367035, False, ""),
 ("Albrecht Dürer", "58", "Saint Antoine lisant devant une ville", 2, ["cb42056942n"], 359916, False, ""),
 ("Marcantonio Raimondi", "16", "La Nativité (Adoration des bergers)", 2, ["cb42119022m", "cb42119047z"], 342530, False, "Deux états à la BnF. L'état des épreuves d'Amsterdam et de New York n'a pas été comparé."),
 ("Albrecht Dürer", "32", "La Vierge au croissant, avec sceptre et couronne étoilée", 2, ["cb42056244d"], 391230, False, "L'article Wikipédia sur une Vierge au croissant de Dürer traite d'une autre planche (Bartsch 30)."),
 ("Martin Schongauer", "1", "L'Ange Gabriel (Annonciation)", 2, ["cb42061197q"], 336165, False, ""),
 ("Martin Schongauer", "33", "La Mort de la Vierge", 2, ["cb42063006s"], 336160, False, "")]
B = {a: {x["ark"]: x for nom in noms for x in lire(sys.argv[1], nom)} for a, noms in BNF.items()}
json.dump({a: list(v.values()) for a, v in B.items()}, open(D / "donnees/bnf.json", "w"), ensure_ascii=False, indent=0)
md = ["# Relecture des dix œuvres proposées", "", "Pour chaque planche : les deux images montrent-elles la même gravure (et non une copie), et la notice BnF la décrit-elle ? "
      "La BnF n'a pas pu être vérifiée par l'image depuis ici : ouvrir le lien.", ""]
sortie = []
for i, (a, b, t, tir, arks, met, wp, rem) in enumerate(O, 1):
    r = (C if tir == 1 else S)[(a, b)]
    bn = [next(x for k, x in B[a].items() if k.endswith(ark)) for ark in arks]
    assert all(f"Bartsch, {b}" in x["refs"] for x in bn), (a, b)
    f = f"{i:02}-{a.split()[-1].replace('ü', 'u')}-B{b}.jpg"
    im = Image.open(pathlib.Path(sys.argv[2]) / f"{a.split()[-1]}_{b}.png").convert("RGB"); k = im.width // 430 - 1  # premier volet : Rijksmuseum ; dernier : objet du Met retenu
    v = Image.new("RGB", (860, im.height), "white"); v.paste(im.crop((0, 18, 430, im.height)), (0, 18)); v.paste(im.crop((430 * k, 18, 430 * k + 430, im.height)), (430, 18))
    d = ImageDraw.Draw(v); d.text((5, 3), "Rijksmuseum " + r["inv"][0], fill="black"); d.text((435, 3), f"Met {met}", fill="black"); v.save(D / "planches" / f, quality=85)
    sortie.append(dict(rang=i, artiste=a, bartsch=b, titre=t, tirage=tir, article_wikipedia=wp, statut="proposée, seconde lecture due", remarque=rem,
                       bnf=[dict(ark=x["ark"], titre=x["titre"], dim=x["dim"], refs=x["refs"]) for x in bn], rijksmuseum=dict(id=r["id"], inv=r["inv"][0], titres=r["titres"], dim=r["dim"][:1], refs=r["refs"]), met=met))
    md += [f"## {i}. {a}, *{t}* (Bartsch {b})", "", "- [ ] même planche au Rijksmuseum et au Met", "- [ ] notice BnF conforme", ""] + ([rem, ""] if rem else []) + [
        "- BnF : " + " ; ".join(f"[{x['titre'].strip('[]')}](https://catalogue.bnf.fr/{x['ark']}), {', '.join(x['dim'])}" for x in bn),
        f"- Rijksmuseum : [{r['inv'][0]}, *{r['titres'][0]}*](https://id.rijksmuseum.nl/{r['id']}), {r['dim'][0] if r['dim'] else ''}", f"- Met : [objet {met}](https://www.metmuseum.org/art/collection/search/{met})", "", f"![Rijksmuseum et Met](planches/{f})", ""]
json.dump(sortie, open(D / "donnees/oeuvres.json", "w"), ensure_ascii=False, indent=1); (D / "RELECTURE.md").write_text("\n".join(md))
print(len(sortie), "œuvres")
