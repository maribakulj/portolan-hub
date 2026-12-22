"""Metropolitan Museum of Art, API de collection v1.1 : un seul champ de texte, que des drapeaux restreignent."""

from __future__ import annotations

import json

from ..modele import Demande, Notice, Panne, Refus
from ..transport import Echange
from .base import Essai, Illisible, Page, Params, Plan, Source, joindre

BASE = "https://collectionapi.metmuseum.org/public/collection"
DRAPEAUX = {"titre": "title", "artiste": "artistOrCulture", "sujet": "tags"}


class Met(Source):
    nom = "met"
    libelle = "Metropolitan Museum of Art, API de collection v1.1"
    adresse = f"{BASE}/v1.1/search"
    page_max = 500
    portee = 10_000
    essais = (
        Essai("texte", {"q": "Dürer"}, {"q": "zzqxv"}, "texte"),
        Essai("titre", {"q": "Melencolia", "title": "true"}, {"q": "zzqxv", "title": "true"}, "titre"),
        Essai("artiste", {"q": "Dürer", "artistOrCulture": "true"}, {"q": "zzqxv", "artistOrCulture": "true"}, "artiste"),
        Essai("sujet", {"q": "Contemplation", "tags": "true"}, {"q": "zzqxv", "tags": "true"}, "sujet"),
        Essai("periode", {"q": "Dürer", "dateBegin": "1514", "dateEnd": "1514"}, {"q": "Dürer", "dateBegin": "2998", "dateEnd": "2999"},
              "periode"),
        Essai("type", {"q": "Dürer", "medium": "Prints"}, {"q": "Dürer", "medium": "zzqxv"}, "type"),
        Essai("mot introuvable ajouté", {"q": "Melencolia Dürer"}, {"q": "Melencolia Dürer zzqxv"}, mots=True),
        Essai("mot courant ajouté", {"q": "Melencolia Dürer"}, {"q": "Melencolia Dürer engraving"}, mots=True),
        Essai("mot introuvable ajouté, title=true", {"q": "Melencolia", "title": "true"}, {"q": "Melencolia zzqxv", "title": "true"},
              mots=True),
        Essai("paramètre inconnu", {"q": "Dürer"}, {"q": "Dürer", "inexistant": "x"}),
        Essai("title sans q", {}, {"title": "Melencolia"}),
        Essai("title=True avec majuscule", {"q": "Dürer"}, {"q": "Dürer", "title": "True"}),
        Essai("dateBegin sans dateEnd", {"q": "Dürer"}, {"q": "Dürer", "dateBegin": "1514"}),
        Essai("département inexistant", {"q": "Dürer"}, {"q": "Dürer", "departmentId": "999"}),
        Essai("title ajouté à artistOrCulture", {"q": "Dürer", "artistOrCulture": "true"},
              {"q": "Dürer", "artistOrCulture": "true", "title": "true"}),
    )

    def traduire(self, d: Demande) -> Plan:
        p = Plan()
        mots = {c: v for c in ("texte", *DRAPEAUX) if (v := getattr(d, c))}
        if mots:
            p.params["q"] = joindre(*mots.values())
        if len(mots) == 1 and "texte" not in mots:
            (c,) = mots
            p.params[DRAPEAUX[c]] = "true"
            p.oui(c, f"q + {DRAPEAUX[c]}=true", True, "artiste ou culture, sans distinction" if c == "artiste" else "")
        else:
            for c in mots:
                if c == "texte":
                    p.oui(c, "q", True)
                else:
                    p.oui(c, "q", False, "un seul champ de texte : cherché avec le reste dans toute la notice")
            if len(p.params.get("q", "").split()) > 1:
                p.sens_du_total = "notices proches des mots cherchés : la source n'exige pas qu'ils y soient tous"
        if d.role:
            p.non("role", "aucun paramètre de rôle")
        if d.periode:
            p.params |= {"dateBegin": str(d.periode[0]), "dateEnd": str(d.periode[1])}
            p.oui("periode", "dateBegin + dateEnd", True)
        if d.type == "estampe":
            p.params["medium"] = "Prints"
            p.oui("type", "medium=Prints", True)
        elif d.type:
            p.non("type", f"type inconnu de l'adaptateur : {d.type}")
        if d.reference:
            p.non("reference", "ni l'API ni l'export ne publient de numéro de catalogue raisonné")
        return p

    def paginer(self, params: Params, debut: int, nombre: int) -> Params:
        return params | {"offset": str(debut), "limit": str(nombre)}

    def lire_page(self, e: Echange) -> Page | str:
        try:
            j = json.loads(e.corps)
            return Page(int(j["total"]), [(str(i), None) for i in j["objectIDs"] or []])
        except (ValueError, KeyError, TypeError) as x:
            raise Illisible(f"{type(x).__name__} : {x}") from x

    def notice(self, id: str) -> Notice | Refus | Panne:
        return self._notice(id, f"{BASE}/v1/objects/{id}", self.accept, "JSON")
