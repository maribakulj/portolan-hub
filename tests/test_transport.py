import io
import urllib.error
import urllib.request

import pytest

from portolan import Direct, HorsJournal, Rejeu


class Rep(io.BytesIO):
    status = 200


def suite(monkeypatch, *issues):
    faits = []

    def ouvrir(r, timeout):
        faits.append(r)
        x = issues[min(len(faits), len(issues)) - 1]
        if isinstance(x, Exception):
            raise x
        return Rep(x)

    monkeypatch.setattr(urllib.request, "urlopen", ouvrir)
    return faits


def http(code):
    return urllib.error.HTTPError("https://x/", code, "", {}, io.BytesIO(b"corps"))


def test_reprise_apres_coupure(monkeypatch):
    faits = suite(monkeypatch, ConnectionResetError(104, "coupée"), http(503), b"ok")
    e = Direct(dormir=lambda s: None).lire("https://x/")
    assert e.corps == "ok" and len(faits) == 3


def test_coupure_durable(monkeypatch):
    faits = suite(monkeypatch, ConnectionResetError(104, "coupée"))
    e = Direct(essais=4, dormir=lambda s: None).lire("https://x/")
    assert e.en_panne and "coupée" in e.motif and len(faits) == 4


@pytest.mark.parametrize(("code", "panne"), [(403, True), (400, False), (404, False)])
def test_pas_d_insistance_sur_un_refus(monkeypatch, code, panne):
    faits = suite(monkeypatch, http(code))
    e = Direct(dormir=lambda s: None).lire("https://x/")
    assert len(faits) == 1 and e.en_panne is panne


def test_l_agent_ne_dit_rien_de_l_utilisateur(monkeypatch):
    faits = suite(monkeypatch, b"ok")
    Direct(dormir=lambda s: None).lire("https://x/")
    assert dict(faits[0].header_items()) == {"User-agent": "portolan/0.1", "Accept": "*/*"}


def test_journal_puis_rejeu(monkeypatch, tmp_path):
    suite(monkeypatch, b"un", b"deux", http(404))
    t = Direct(tmp_path, dormir=lambda s: None)
    attendus = [t.lire("https://x/a"), t.lire("https://x/a"), t.lire("https://x/b")]
    r = Rejeu(tmp_path)
    assert [r.lire("https://x/a"), r.lire("https://x/a"), r.lire("https://x/b")] == attendus
    with pytest.raises(HorsJournal):
        r.lire("https://x/autre")


def test_une_panne_se_rejoue_en_panne(monkeypatch, tmp_path):
    suite(monkeypatch, TimeoutError("trop long"))
    Direct(tmp_path, essais=2, dormir=lambda s: None).lire("https://x/")
    assert Rejeu(tmp_path).lire("https://x/").en_panne
