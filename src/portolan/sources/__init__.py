from .bnf import BnF
from .met import Met
from .rijksmuseum import Rijksmuseum

SOURCES = {s.nom: s for s in (BnF, Rijksmuseum, Met)}
