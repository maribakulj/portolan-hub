"""Contrat commun : traduire une demande, chercher, relire une notice. Chaque source dit comment ; rien n'est lissé."""

from __future__ import annotations

import urllib.parse
from dataclasses import dataclass, field

from ..modele import Demande, Indemandable, NonTraduit, Notice, Panne, Refus, Reponse, Resultat, Traduction
from ..transport import Echange

Params = dict[str, str]


class Illisible(ValueError):
    """Le corps reçu n'est pas ce que la source promet."""


@dataclass(frozen=True)
class Page:
    total: int
    resultats: list[tuple[str, str | None]]  # (identifiant, titre éventuel), dans l'ordre reçu
    suivante: str | None = None


@dataclass(frozen=True)
class Essai:
    """Deux requêtes qui ne diffèrent que par un point ; comparer leurs totaux dit ce que la source en fait."""

    nom: str
    temoin: Params
    variante: Params
    critere: str | None = None  # essai d'un critère : témoin plausible, variante impossible
    mots: bool = False  # la variante ajoute un mot : la source les exige-t-elle tous ?


@dataclass
class Plan:
    params: Params = field(default_factory=dict)
    traduits: list[Traduction] = field(default_factory=list)
    non_traduits: list[NonTraduit] = field(default_factory=list)
    sens_du_total: str = "notices qui remplissent tous les critères envoyés"

    def oui(self, critere: str, champ: str, dedie: bool, note: str = "") -> None:
        self.traduits.append(Traduction(critere, champ, dedie, note))

    def non(self, critere: str, raison: str) -> None:
        self.non_traduits.append(NonTraduit(critere, raison))


class Source:
    nom: str
    libelle: str
    adresse: str
    accept = "application/json"
    intervalle = 0.2  # secondes entre deux requêtes
    page_max: int  # résultats par requête
    portee: int | None = None  # rang au-delà duquel la source ne rend plus rien
    essais: tuple[Essai, ...] = ()

    def __init__(self, transport) -> None:
        self.transport = transport

    # --- à écrire pour chaque source ---------------------------------------------------------------------------
    def traduire(self, d: Demande) -> Plan:
        raise NotImplementedError

    def paginer(self, params: Params, debut: int, nombre: int) -> Params:
        """Paramètres de la page qui commence au rang `debut` (à partir de zéro)."""
        raise NotImplementedError

    def lire_page(self, e: Echange) -> Page | str:
        """Page de résultats, ou motif de refus si la source dit non. Lève Illisible si le corps n'est pas exploitable."""
        raise NotImplementedError

    def notice(self, id: str) -> Notice | Refus | Panne:
        raise NotImplementedError

    # --- commun ------------------------------------------------------------------------------------------------
    def url(self, params: Params) -> str:
        return self.adresse + ("?" + urllib.parse.urlencode(params) if params else "")

    def page(self, url: str) -> tuple[Page | Refus | Panne, str]:
        """Une requête de recherche et son heure."""
        e = self.transport.lire(url, self.accept, self.intervalle)
        if e.en_panne:
            return Panne(self.nom, url, e.heure, e.motif), e.heure
        if e.statut >= 400:
            return Refus(self.nom, url, e.heure, e.statut, e.corps[:300]), e.heure
        try:
            p = self.lire_page(e)
        except Illisible as x:
            return Panne(self.nom, url, e.heure, f"réponse illisible : {x}"), e.heure
        return (Refus(self.nom, url, e.heure, e.statut, p) if isinstance(p, str) else p), e.heure

    def chercher(self, d: Demande) -> Reponse | Indemandable | Refus | Panne:
        plan = self.traduire(d)
        if not plan.traduits:
            return Indemandable(self.nom, d, tuple(plan.non_traduits))
        voulu = min(d.limite, self.portee or d.limite)
        url: str | None = self.url(self.paginer(plan.params, 0, min(voulu, self.page_max)))
        urls, vus, total, heure, alertes = [], [], 0, "", []
        while url:
            p, h = self.page(url)
            if not isinstance(p, Page):
                return p  # une page manquante rend toute la réponse indéterminée : pas de liste partielle rendue pour entière
            urls.append(url)
            if len(urls) == 1:
                total, heure = p.total, h
            elif p.total != total:
                alertes.append(f"le total a changé pendant la lecture : {total}, puis {p.total}")
            vus += p.resultats
            reste = min(voulu, total) - len(vus)
            if reste <= 0:
                break
            if not p.resultats:
                return Panne(self.nom, url, h, f"liste tronquée : {len(vus)} résultats reçus sur {min(voulu, total)} attendus")
            url = p.suivante or self.url(self.paginer(plan.params, len(vus), min(reste, self.page_max)))
        if self.portee and d.limite > self.portee and total > self.portee:
            alertes.append(f"la source ne rend rien au-delà du rang {self.portee}")
        ids = [i for i, _ in vus[:voulu]]
        if len(set(ids)) < len(ids):
            alertes.append("des identifiants reviennent plusieurs fois dans la liste")
        return Reponse(self.nom, d, tuple(urls), heure, tuple(plan.traduits), tuple(plan.non_traduits), total, plan.sens_du_total,
                       tuple(Resultat(n, i, t) for n, (i, t) in enumerate(vus[:voulu], 1)), tuple(alertes))

    def _notice(self, id: str, url: str, accept: str, format: str) -> Notice | Refus | Panne:
        e = self.transport.lire(url, accept, self.intervalle)
        if e.en_panne:
            return Panne(self.nom, url, e.heure, e.motif)
        if e.statut >= 400:
            return Refus(self.nom, url, e.heure, e.statut, e.corps[:300])
        return Notice(self.nom, id, url, e.heure, format, e.corps)


def joindre(*morceaux: str | None) -> str:
    return " ".join(m.strip() for m in morceaux if m)
