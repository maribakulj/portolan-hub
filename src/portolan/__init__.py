"""Portolan : poser la même demande à plusieurs collections et montrer ce que chacune laisse trouver."""

from .modele import CRITERES, Demande, Indemandable, NonTraduit, Notice, Panne, Refus, Reponse, Resultat, Traduction
from .sonde import capacites, sonder
from .sources import SOURCES
from .transport import Direct, HorsJournal, Rejeu


def ouvrir(nom: str, transport: Direct | Rejeu | None = None):
    """Une source prête à l'emploi, sur le réseau ou sur un journal."""
    return SOURCES[nom](transport or Direct())


__all__ = ["CRITERES", "SOURCES", "Demande", "Direct", "HorsJournal", "Indemandable", "NonTraduit", "Notice", "Panne", "Refus", "Rejeu",
           "Reponse", "Resultat", "Traduction", "capacites", "ouvrir", "sonder"]
