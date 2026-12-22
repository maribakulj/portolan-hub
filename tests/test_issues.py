"""Une panne n'est pas un zéro, un refus non plus, et rien n'est abandonné en silence."""

import pytest
from faux import Faux, bnf, met, rijks

from portolan import SOURCES, Demande, Indemandable, Notice, Panne, Refus, Reponse

TITRE = Demande(titre="Melencolia")
ZERO = {"bnf": bnf(0), "rijksmuseum": rijks(0), "met": met(0)}
TOUTES = pytest.mark.parametrize("nom", SOURCES)


@TOUTES
def test_zero_resultat_est_une_reponse(nom):
    r = SOURCES[nom](Faux(ZERO[nom])).chercher(TITRE)
    assert isinstance(r, Reponse) and r.total == 0 and r.resultats == () and r.complete


@TOUTES
@pytest.mark.parametrize("rate", [(0, "ConnectionResetError"), (429, ""), (503, ""), (403, "bloqué"), (200, ""),
                                  (200, "<html>maintenance</html>")])
def test_une_panne_n_est_pas_un_zero(nom, rate):
    assert isinstance(SOURCES[nom](Faux(rate)).chercher(TITRE), Panne)


@TOUTES
def test_reponse_coupee_au_milieu(nom):
    statut, corps = {"bnf": bnf(1, ["ark:/12148/cb1"]), "rijksmuseum": rijks(1, ["2001"]), "met": met(1, [1])}[nom]
    assert isinstance(SOURCES[nom](Faux((statut, corps[:-9]))).chercher(TITRE), Panne)


@TOUTES
def test_liste_plus_courte_qu_annonce(nom):
    assert isinstance(SOURCES[nom](Faux({"bnf": bnf(7), "rijksmuseum": rijks(7), "met": met(7)}[nom])).chercher(TITRE), Panne)


def test_panne_a_la_deuxieme_page():
    pages = Faux(rijks(150, range(100), "https://data.rijksmuseum.nl/suite"), (0, "coupure"))
    assert isinstance(SOURCES["rijksmuseum"](pages).chercher(Demande(titre="x", limite=150)), Panne)


def test_refus_du_rijksmuseum_et_diagnostic_de_la_bnf():
    r = SOURCES["rijksmuseum"](Faux((400, '{"detail":"Unsupported query parameter: x"}'))).chercher(TITRE)
    assert isinstance(r, Refus) and "Unsupported" in r.motif
    r = SOURCES["bnf"](Faux(bnf(0, diag="info:srw/diagnostic/1/16"))).chercher(TITRE)
    assert isinstance(r, Refus) and "1/16" in r.motif


@pytest.mark.parametrize("nom", ["rijksmuseum", "met"])
def test_indemandable_n_envoie_rien(nom):
    t = Faux(ZERO[nom])
    r = SOURCES[nom](t).chercher(Demande(reference="Bartsch 74", role="graveur"))
    assert isinstance(r, Indemandable) and {n.critere for n in r.non_traduits} == {"reference", "role"} and t.urls == []


@TOUTES
def test_chaque_critere_est_traduit_ou_declare_perdu(nom):
    d = Demande("a", "b", "c", "d", "graveur", (1500, 1520), "estampe", "Bartsch 1")
    r = SOURCES[nom](Faux(ZERO[nom])).chercher(d)
    vus = [t.critere for t in r.traduits] + [n.critere for n in r.non_traduits]
    assert sorted(vus) == sorted(d.criteres())


@TOUTES
def test_type_inconnu_declare(nom):
    r = SOURCES[nom](Faux(ZERO[nom])).chercher(Demande(artiste="Dürer", type="tapisserie"))
    assert [n.critere for n in r.non_traduits] == ["type"]


def test_notices():
    assert isinstance(SOURCES["met"](Faux((404, "not found"))).notice("1"), Refus)
    assert isinstance(SOURCES["bnf"](Faux(bnf(0))).notice("ark:/12148/cb1"), Refus)
    assert isinstance(SOURCES["bnf"](Faux((200, "<coupé"))).notice("ark:/12148/cb1"), Panne)
    assert isinstance(SOURCES["rijksmuseum"](Faux((0, "coupure"))).notice("1"), Panne)
    n = SOURCES["met"](Faux((200, '{"objectID":1}'))).notice("1")
    assert isinstance(n, Notice) and n.brut == '{"objectID":1}'
