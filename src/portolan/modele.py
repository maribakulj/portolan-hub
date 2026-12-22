"""Ce qu'on demande et ce qu'on obtient. Aucune notice pivot : les notices restent telles que reçues."""

from __future__ import annotations

from dataclasses import dataclass, fields

ASSEZ_POUR_JUGER = 8  # en dessous, une suite d'identifiants croissants peut être un hasard

CRITERES = ("texte", "titre", "artiste", "sujet", "role", "periode", "type", "reference")


@dataclass(frozen=True)
class Demande:
    """Une demande indépendante de toute source. `limite` est le nombre de résultats voulus."""

    texte: str | None = None  # mots cherchés partout
    titre: str | None = None
    artiste: str | None = None
    sujet: str | None = None
    role: str | None = None  # rôle de l'artiste : « graveur »…
    periode: tuple[int, int] | None = None  # années de début et de fin, comprises
    type: str | None = None  # « estampe » est le seul type connu en version 1
    reference: str | None = None  # catalogue raisonné : « Bartsch 74 »
    limite: int = 50

    def __post_init__(self) -> None:
        for c in fields(self):
            v = getattr(self, c.name)
            if isinstance(v, str) and not v.strip():
                raise ValueError(f"critère vide : {c.name}")
        if not self.criteres():
            raise ValueError("une demande a besoin d'au moins un critère")
        if self.limite < 1:
            raise ValueError("la limite doit être positive")
        if self.periode and self.periode[0] > self.periode[1]:
            raise ValueError("période inversée")

    def criteres(self) -> dict[str, object]:
        return {c: getattr(self, c) for c in CRITERES if getattr(self, c) is not None}


@dataclass(frozen=True)
class Traduction:
    """Comment un critère a été envoyé. `dedie` : la source a un champ fait pour lui ; sinon on a pris un champ voisin."""

    critere: str
    champ: str
    dedie: bool
    note: str = ""


@dataclass(frozen=True)
class NonTraduit:
    critere: str
    raison: str


@dataclass(frozen=True)
class Resultat:
    rang: int
    id: str
    titre: str | None = None  # seulement si la liste de résultats de la source le donne


def ordre(ids: list[str]) -> str:
    """Résultats classés par la source, ou simplement rangés par identifiant ? Jugé sur la liste reçue."""
    if len(ids) < ASSEZ_POUR_JUGER:
        return "trop peu de résultats pour juger"
    suites = [ids, [int(i) for i in ids]] if all(i.isdigit() for i in ids) else [ids]
    return "par identifiant" if any(s in (sorted(s), sorted(s, reverse=True)) for s in suites) else "propre à la source"


@dataclass(frozen=True)
class Reponse:
    """La source a répondu. Zéro résultat est une réponse ; une panne n'en est pas une."""

    source: str
    demande: Demande
    urls: tuple[str, ...]
    heure: str
    traduits: tuple[Traduction, ...]
    non_traduits: tuple[NonTraduit, ...]
    total: int
    sens_du_total: str  # ce que la source a compté, d'après la sonde
    resultats: tuple[Resultat, ...]
    alertes: tuple[str, ...] = ()

    @property
    def complete(self) -> bool:
        """Tous les résultats annoncés ont été reçus."""
        return len(self.resultats) >= self.total

    @property
    def ordre(self) -> str:
        """« par identifiant » : le rang ne dit rien de la pertinence."""
        return ordre([r.id for r in self.resultats])


@dataclass(frozen=True)
class Indemandable:
    """Aucun critère de la demande n'a d'équivalent dans la source : rien n'a été envoyé."""

    source: str
    demande: Demande
    non_traduits: tuple[NonTraduit, ...]


@dataclass(frozen=True)
class Refus:
    """La source a compris qu'on lui parlait et a dit non : critère inconnu, identifiant inexistant…"""

    source: str
    url: str
    heure: str
    statut: int
    motif: str


@dataclass(frozen=True)
class Panne:
    """Pas de réponse exploitable : coupure, quota, blocage, contenu illisible ou tronqué. Ne vaut jamais zéro résultat."""

    source: str
    url: str
    heure: str
    motif: str


@dataclass(frozen=True)
class Notice:
    source: str
    id: str
    url: str
    heure: str
    format: str
    brut: str
