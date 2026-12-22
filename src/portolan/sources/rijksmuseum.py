"""Rijksmuseum, Search API : filtres stricts, identifiants seuls, aucun plein texte."""

from __future__ import annotations

import json

from ..modele import Demande, Notice, Panne, Refus
from ..transport import Echange
from .base import Essai, Illisible, Page, Params, Plan, Source, joindre


def _motif_annees(debut: int, fin: int) -> tuple[str, bool] | None:
    """Plus petit motif à jokers couvrant la période, et s'il la couvre exactement. None hors des années à quatre chiffres.

    L'API compare le motif à la date écrite (« c. 1470 - 1491 »). Sans les étoiles, « 14?? » écarterait toutes les fourchettes."""
    if not (1000 <= debut <= fin <= 9999):
        return None
    for jokers in range(4):
        pas = 10**jokers
        if debut // pas == fin // pas:
            return "*" + str(debut)[: 4 - jokers] + "?" * jokers + "*", debut % pas == 0 and fin % pas == pas - 1
    return None


class Rijksmuseum(Source):
    nom = "rijksmuseum"
    libelle = "Rijksmuseum, Search API"
    adresse = "https://data.rijksmuseum.nl/search/collection"
    page_max = 100
    essais = (
        Essai("titre", {"title": "Melancholie"}, {"title": "zzqxv"}, "titre"),
        Essai("artiste", {"creator": "Dürer"}, {"creator": "zzqxv"}, "artiste"),
        Essai("sujet", {"description": "engel"}, {"description": "zzqxv"}, "sujet"),
        Essai("periode", {"creator": "Dürer", "creationDate": "*1514*"}, {"creator": "Dürer", "creationDate": "*299?*"}, "periode"),
        Essai("type", {"creator": "Dürer", "type": "print"}, {"creator": "Dürer", "type": "zzqxv"}, "type"),
        Essai("mot introuvable ajouté", {"title": "Melancholie"}, {"title": "Melancholie zzqxv"}, mots=True),
        Essai("paramètre inconnu", {"creator": "Dürer"}, {"creator": "Dürer", "inexistant": "x"}),
        Essai("motif de siècle sans étoiles", {"creator": "Schongauer"}, {"creator": "Schongauer", "creationDate": "14??"}),
        Essai("motif de siècle avec étoiles", {"creator": "Dürer"}, {"creator": "Dürer", "creationDate": "*14??*"}),
        Essai("période écrite 1514-1516", {"creator": "Dürer"}, {"creator": "Dürer", "creationDate": "1514-1516"}),
    )

    def traduire(self, d: Demande) -> Plan:
        p = Plan()
        if d.titre or d.texte:
            p.params["title"] = joindre(d.titre, d.texte)
        if d.texte:
            p.oui("texte", "title", False, "pas de plein texte ; cherché dans les titres")
        if d.titre:
            p.oui("titre", "title", True)
        if d.artiste:
            p.params["creator"] = d.artiste
            p.oui("artiste", "creator", True)
        if d.sujet:
            p.params["description"] = d.sujet
            p.oui("sujet", "description", False, "mots de la description, rédigée surtout en néerlandais")
        if d.role:
            p.non("role", "aucun paramètre de rôle")
        if d.periode:
            if m := _motif_annees(*d.periode):
                p.params["creationDate"] = m[0]
                p.oui("periode", "creationDate", True,
                      "une fourchette n'est vue que par ses bornes" + ("" if m[1] else f" ; élargie à {m[0]}, faute d'intervalle"))
            else:
                p.non("periode", "aucun motif de date à quatre chiffres ne couvre cette période")
        if d.type == "estampe":
            p.params["type"] = "print"
            p.oui("type", "type", True)
        elif d.type:
            p.non("type", f"type inconnu de l'adaptateur : {d.type}")
        if d.reference:
            p.non("reference", "les numéros de catalogue sont dans la notice, mais aucun paramètre ne les cherche")
        return p

    def paginer(self, params: Params, debut: int, nombre: int) -> Params:
        return dict(params)  # pages de 100, enchaînées par le lien « next »

    def lire_page(self, e: Echange) -> Page | str:
        try:
            j = json.loads(e.corps)
            ids = [x["id"].rsplit("/", 1)[-1] for x in j.get("orderedItems", [])]
            return Page(int(j["partOf"]["totalItems"]), [(i, None) for i in ids], (j.get("next") or {}).get("id"))
        except (ValueError, KeyError, TypeError, AttributeError) as x:
            raise Illisible(f"{type(x).__name__} : {x}") from x

    def notice(self, id: str) -> Notice | Refus | Panne:
        return self._notice(id, f"https://data.rijksmuseum.nl/{id}", "application/ld+json", "Linked Art, JSON-LD")
