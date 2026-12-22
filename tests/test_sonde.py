from urllib.parse import parse_qs, urlsplit

from faux import Faux, met

from portolan import SOURCES, capacites, sonder

DIX = list(range(1, 11))


def verdicts(comportement):
    return {e["essai"]: e["verdict"] for e in sonder(SOURCES["met"](Faux(comportement)))["essais"]}


def test_source_qui_ignore_tout():
    v = verdicts(lambda url: met(500, DIX))
    assert set(v.values()) == {"ignoré en silence", "tous les mots ne sont pas exigés"}


def test_source_qui_filtre_et_refuse_l_inconnu():
    def source(url):
        q = parse_qs(urlsplit(url).query)
        if "inexistant" in q:
            return 400, "paramètre inconnu"
        impossible = q.get("q") == ["zzqxv"] or q.get("medium") == ["zzqxv"] or q.get("dateBegin") == ["2998"]
        return met(0) if impossible else met(10, DIX)

    v = verdicts(source)
    assert all(v[c] == "filtre" for c in ("texte", "titre", "artiste", "sujet", "periode", "type"))
    assert v["paramètre inconnu"] == "refusé"


def test_mot_ajoute():
    def source(url):
        mots = parse_qs(urlsplit(url).query).get("q", [""])[0].split()
        return met({"engraving": 551, "zzqxv": 0}.get(mots[-1] if mots else "", 7), DIX[:7])

    v = verdicts(source)
    assert v["mot introuvable ajouté"] == "tous les mots sont exigés" and v["mot courant ajouté"] == "un mot de plus élargit"


def test_une_panne_rend_l_essai_indetermine():
    assert set(verdicts((0, "coupure")).values()) == {"indéterminé"}


def test_un_temoin_vide_ne_prouve_rien():
    assert verdicts(met(0))["titre"] == "sans effet visible"


def test_toute_source_essaie_chaque_critere_qu_elle_traduit():
    from portolan import Demande

    tout = Demande("a", "b", "c", "d", "graveur", (1500, 1599), "estampe", "Bartsch 1")
    for nom, S in SOURCES.items():
        traduits = {t.critere for t in S(None).traduire(tout).traduits}
        assert traduits == {x.critere for x in S.essais if x.critere} | ({"texte"} if nom == "rijksmuseum" else set())


def test_les_observations_livrees_couvrent_les_criteres_offerts():
    for nom in SOURCES:
        c = capacites(nom)["criteres"]
        assert not [k for k, v in c.items() if v["verdict"] in ("non sondé", "indéterminé", "ignoré en silence")], nom
