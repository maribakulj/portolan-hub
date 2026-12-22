"""Contrôle à blanc du jugement, sans réseau : python etape-2/essai.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from pilote import juger, mots, demandes, FORMULATIONS
from portolan import Demande, Reponse, Resultat
def rep(ids, total=None): return Reponse("met", Demande(texte="x"), ("u",), "", (), (), len(ids) if total is None else total, "", tuple(Resultat(n, str(i)) for n, i in enumerate(ids, 1)))
melee = [9, 3, 7, 1, 12, 5, 8, 2, 30, 4, 11, 6]
croissante = list(range(1, 13))
assert juger(rep(melee), 10, ["7"], True) == ("trouvée", 3)
assert juger(rep(melee), 10, ["6"], True) == ("enfouie", 12)
assert juger(rep(melee), 50, ["6"], True) == ("trouvée", 12)
assert juger(rep(melee, 900), 10, ["99"], True) == ("enfouie", None)
assert juger(rep(melee, 900), 10, ["99"], False) == ("introuvable", None)
assert juger(rep(melee, 900), 10, ["99"], None)[0] == "indéterminée"
assert juger(rep(croissante), 10, ["3"], True) == ("enfouie", None)      # liste non classée de 12 : le rang 3 ne compte pas
assert juger(rep(croissante[:9]), 10, ["3"], True) == ("trouvée", None)
assert juger(rep(croissante, 40), 50, ["3"], True)[0] == "trouvée"
assert juger(rep([]), 10, ["3"], False) == ("introuvable", None)
assert mots("L'Âge d'or, no. 5") == {"age", "or", "no", "5"}
o = dict(artiste="A B", titre_fr="T", titre_en="U", sujet_fr="s", sujet_en="v", bartsch="4", periode=[1400, 1500])
assert all(len(demandes(o, f)) == 2 for f in FORMULATIONS)
print("ok")
