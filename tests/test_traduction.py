"""Ce qui part vraiment vers chaque source."""

from urllib.parse import parse_qs, urlsplit

import pytest
from faux import Faux, bnf, met, rijks

from portolan import SOURCES, Demande

VIDE = {"bnf": bnf(0), "rijksmuseum": rijks(0), "met": met(0)}


def envoi(nom, **criteres):
    t = Faux(VIDE[nom])
    r = SOURCES[nom](t).chercher(Demande(**criteres))
    return {k: v[0] for k, v in parse_qs(urlsplit(t.urls[0]).query).items()}, r


def test_bnf_index_nommes():
    q, _ = envoi("bnf", titre="Melencolia", artiste="Dürer", periode=(1514, 1514))
    assert q["query"] == ('bib.title all "Melencolia" and bib.author all "Dürer" and '
                          'bib.publicationdate >= "1514" and bib.publicationdate <= "1514"')


def test_bnf_un_guillemet_ne_sort_pas_de_la_chaine():
    q, _ = envoi("bnf", titre='x" or bib.anywhere all "y\\')
    assert q["query"] == 'bib.title all "x or bib.anywhere all y"'


def test_rijksmuseum_filtres():
    q, r = envoi("rijksmuseum", titre="Melancholie", artiste="Dürer", type="estampe")
    assert q == {"title": "Melancholie", "creator": "Dürer", "type": "print"} and all(t.dedie for t in r.traduits)
    q, r = envoi("rijksmuseum", texte="Melencolia Dürer")
    assert q == {"title": "Melencolia Dürer"} and not r.traduits[0].dedie


@pytest.mark.parametrize(("periode", "motif", "exact"), [
    ((1514, 1514), "*1514*", True), ((1510, 1519), "*151?*", True), ((1500, 1599), "*15??*", True), ((1514, 1516), "*151?*", False),
    ((1495, 1505), "*1???*", False), ((1000, 1999), "*1???*", True)])
def test_rijksmuseum_periode(periode, motif, exact):
    q, r = envoi("rijksmuseum", periode=periode)
    assert q["creationDate"] == motif and ("élargie" not in r.traduits[0].note) is exact


def test_rijksmuseum_periode_sans_motif():
    _, r = envoi("rijksmuseum", artiste="x", periode=(900, 1100))
    assert [n.critere for n in r.non_traduits] == ["periode"]


def test_met_un_seul_critere_de_texte_a_son_drapeau():
    for critere, drapeau in (("titre", "title"), ("artiste", "artistOrCulture"), ("sujet", "tags")):
        q, r = envoi("met", **{critere: "x"})
        assert q["q"] == "x" and q[drapeau] == "true" and r.traduits[0].dedie
        assert "tous les critères" in r.sens_du_total


def test_met_deux_criteres_de_texte_se_fondent_et_c_est_dit():
    q, r = envoi("met", titre="Melencolia", artiste="Dürer")
    assert q["q"] == "Melencolia Dürer" and not {"title", "artistOrCulture"} & set(q)
    assert not any(t.dedie for t in r.traduits) and "n'exige pas" in r.sens_du_total


def test_met_n_envoie_jamais_une_date_seule():
    q, _ = envoi("met", artiste="Dürer", periode=(1514, 1520))
    assert (q["dateBegin"], q["dateEnd"]) == ("1514", "1520")


def test_pages_et_portee():
    def met_reel(url):
        q = parse_qs(urlsplit(url).query)
        debut, n = int(q["offset"][0]), int(q["limit"][0])
        assert n <= 500 and debut + n <= 10_000
        return met(12_000, list(range(debut, debut + n)))

    t = Faux(met_reel)
    r = SOURCES["met"](t).chercher(Demande(texte="x", limite=11_000))
    assert len(r.resultats) == 10_000 and len(t.urls) == 20 and not r.complete and "10000" in r.alertes[0]
    assert [x.rang for x in r.resultats[:2]] == [1, 2]


def test_limite_respectee():
    r = SOURCES["rijksmuseum"](Faux(rijks(414, range(100), "https://x/suite"))).chercher(Demande(artiste="Dürer", limite=10))
    assert len(r.resultats) == 10 and r.total == 414


def test_ordre_juge_sur_la_reponse():
    def r(ids):
        return SOURCES["met"](Faux(met(len(ids), ids))).chercher(Demande(texte="x")).ordre
    assert r([1, 2, 3, 4, 5, 6, 7, 80, 100]) == "par identifiant"
    assert r([5, 2, 3, 4, 1, 6, 7, 8]) == "propre à la source"
    assert r([1, 2, 3]).startswith("trop peu")


@pytest.mark.parametrize("mauvais", [{}, {"titre": " "}, {"titre": "x", "limite": 0}, {"periode": (1600, 1500)}])
def test_demandes_invalides(mauvais):
    with pytest.raises(ValueError):
        Demande(**mauvais)
