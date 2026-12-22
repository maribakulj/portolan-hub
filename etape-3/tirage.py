"""Ordre de parcours, reproductible : python3 tirage.py <dossier moisson OAI>  ->  donnees/ordre.json"""

import json
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "etape-0"))
from tirage import notices  # noqa: E402

D = pathlib.Path(__file__).parent / "donnees"
ELIGIBLES = sorted(
    [
        "Wenceslaus Hollar",
        "Jacques Callot",
        "Robert Nanteuil",
        "Odilon Redon",
        "Charles Meryon",
        "Henri de Toulouse-Lautrec",
        "Félix Bracquemond",
        "Claude Lorrain",
        "Théodore Géricault",
        "Louis Marin Bonnet",
        "François Boucher",
        "Jean Honoré Fragonard",
        "Jacques Bellange",
        "Abraham Bosse",
        "Edouard Manet",
        "Pierre Bonnard",
        "Hubert Robert",
        "Édouard Vuillard",
        "Paul Gauguin",
        "Jean François Millet",
        "Camille Corot",
        "Maurice Denis",
        "Edgar Degas",
    ]
)
alea = random.Random(20261223)
ordre = ELIGIBLES[:]
alea.shuffle(ordre)
N = sorted(notices(sys.argv[1]), key=lambda n: int(n["id"]))
sortie = []
for a in ordre:
    li = [n for n in N if n["artiste"] == a]
    alea.shuffle(li)
    sortie.append(dict(artiste=a, total=len(li), notices=li[:40]))
D.mkdir(exist_ok=True)
json.dump(sortie, open(D / "ordre.json", "w"), ensure_ascii=False, indent=0)
print([(x["artiste"], x["total"]) for x in sortie])
