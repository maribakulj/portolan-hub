"""BnF, catalogue général, par SRU 1.2 : index nommés combinés en CQL."""

from __future__ import annotations

import xml.etree.ElementTree as ET

from ..modele import Demande, Notice, Panne, Refus
from ..transport import Echange
from .base import Essai, Illisible, Page, Params, Plan, Source

SRW = "{http://www.loc.gov/zing/srw/}"
DC = "{http://purl.org/dc/elements/1.1/}"
SD = "{http://www.loc.gov/zing/srw/diagnostic/}"
IMAGE = 'bib.doctype any "i"'


def _cql(index: str, valeur: str, relation: str = "all") -> str:
    # Un guillemet fermerait la chaîne CQL ; une barre oblique inverse l'échapperait.
    propre = " ".join(valeur.replace('"', " ").replace("\\", " ").split())
    return f'{index} {relation} "{propre}"'


def _requete(cql: str) -> Params:
    return {"version": "1.2", "operation": "searchRetrieve", "recordSchema": "dublincore", "query": cql}


class BnF(Source):
    nom = "bnf"
    libelle = "BnF, catalogue général"
    adresse = "https://catalogue.bnf.fr/api/SRU"
    accept = "application/xml"
    intervalle = 1.5
    page_max = 100
    essais = (
        Essai("texte", _requete(_cql("bib.anywhere", "Dürer")), _requete(_cql("bib.anywhere", "zzqxv")), "texte"),
        Essai("titre", _requete(_cql("bib.title", "Melencolia")), _requete(_cql("bib.title", "zzqxv")), "titre"),
        Essai("artiste", _requete(_cql("bib.author", "Dürer")), _requete(_cql("bib.author", "zzqxv")), "artiste"),
        Essai("sujet", _requete(_cql("bib.subject", "mélancolie")), _requete(_cql("bib.subject", "zzqxv")), "sujet"),
        Essai("role", _requete(_cql("bib.author", "Dürer") + " and " + _cql("bib.authorRole", "graveur", "any")),
              _requete(_cql("bib.author", "Dürer") + " and " + _cql("bib.authorRole", "zzqxv", "any")), "role"),
        Essai("periode", _requete('bib.author all "Dürer" and bib.publicationdate >= "1514" and bib.publicationdate <= "1514"'),
              _requete('bib.author all "Dürer" and bib.publicationdate >= "2998" and bib.publicationdate <= "2999"'), "periode"),
        Essai("type", _requete(_cql("bib.author", "Dürer") + " and " + IMAGE),
              _requete(_cql("bib.author", "Dürer") + ' and bib.doctype any "?"'), "type"),
        Essai("reference", _requete(_cql("bib.anywhere", "Dürer Bartsch 74")), _requete(_cql("bib.anywhere", "Dürer Bartsch 99999")),
              "reference"),
        Essai("mot introuvable ajouté", _requete(_cql("bib.anywhere", "Melencolia Dürer")),
              _requete(_cql("bib.anywhere", "Melencolia Dürer zzqxv")), mots=True),
        Essai("index inconnu", _requete(_cql("bib.author", "Dürer")), _requete('bib.author all "Dürer" and bib.inexistant all "x"')),
        Essai("paramètre inconnu", _requete(_cql("bib.author", "Dürer")), _requete(_cql("bib.author", "Dürer")) | {"inexistant": "x"}),
    )

    def traduire(self, d: Demande) -> Plan:
        p, cql = Plan(), []

        def et(critere: str, index: str, clause: str, dedie: bool, note: str = "") -> None:
            cql.append(clause)
            p.oui(critere, index, dedie, note)

        if d.texte:
            et("texte", "bib.anywhere", _cql("bib.anywhere", d.texte), True)
        if d.titre:
            et("titre", "bib.title", _cql("bib.title", d.titre), True)
        if d.artiste:
            et("artiste", "bib.author", _cql("bib.author", d.artiste), True)
        if d.sujet:
            et("sujet", "bib.subject", _cql("bib.subject", d.sujet), True)
        if d.role:
            et("role", "bib.authorRole", _cql("bib.authorRole", d.role, "any"), True,
               "le rôle peut être celui d'un autre auteur de la même notice")
        if d.periode:
            et("periode", "bib.publicationdate",
               f'bib.publicationdate >= "{d.periode[0]}" and bib.publicationdate <= "{d.periode[1]}"', True)
        if d.type == "estampe":
            et("type", "bib.doctype", IMAGE, False, "image fixe : photographies, affiches et dessins compris")
        elif d.type:
            p.non("type", f"type inconnu de l'adaptateur : {d.type}")
        if d.reference:
            et("reference", "bib.anywhere", _cql("bib.anywhere", d.reference), False, "pas d'index propre ; cherché dans toute la notice")
        p.params = _requete(" and ".join(cql))
        return p

    def paginer(self, params: Params, debut: int, nombre: int) -> Params:
        return params | {"startRecord": str(debut + 1), "maximumRecords": str(nombre)}

    @staticmethod
    def _racine(corps: str) -> ET.Element:
        try:
            return ET.fromstring(corps)
        except ET.ParseError as x:
            raise Illisible(str(x)) from x

    def lire_page(self, e: Echange) -> Page | str:
        r = self._racine(e.corps)
        diag = [t.strip() for x in r.iter() if x.tag.startswith(SD) and (t := x.text or "").strip()]
        if diag:
            return " ; ".join(diag)
        n = r.findtext(f"{SRW}numberOfRecords")
        if n is None or not n.isdigit():
            raise Illisible("pas de numberOfRecords")
        res = []
        for rec in r.iter(f"{SRW}record"):
            ark = (rec.findtext(f"{SRW}recordIdentifier") or "").strip()
            if not ark:
                raise Illisible("notice sans identifiant")
            res.append((ark, rec.findtext(f".//{DC}title")))
        return Page(int(n), res)

    def notice(self, id: str) -> Notice | Refus | Panne:
        q = _requete(_cql("bib.persistentid", id, "any")) | {"recordSchema": "intermarcXchange"}
        n = self._notice(id, self.url(self.paginer(q, 0, 1)), self.accept, "intermarcXchange, dans son enveloppe SRU")
        if not isinstance(n, Notice):
            return n
        try:
            r = self._racine(n.brut)
        except Illisible as x:
            return Panne(self.nom, n.url, n.heure, f"réponse illisible : {x}")
        if r.findtext(f"{SRW}numberOfRecords") == "0":
            return Refus(self.nom, n.url, n.heure, 200, "aucune notice à cet identifiant")
        if r.find(f".//{SRW}recordData") is None:
            return Panne(self.nom, n.url, n.heure, "réponse sans notice")
        return n
