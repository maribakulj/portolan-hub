"""Rejeu d'une vraie recherche, enregistrée le 22 décembre 2026, et ligne de commande."""

import json
import pathlib

import pytest

from portolan import Demande, Rejeu, Reponse, ouvrir
from portolan.cli import main

JOURNAL = pathlib.Path(__file__).parent / "journaux" / "melencolia"
DEMANDE = Demande(titre="Melencolia", artiste="Dürer", reference="Bartsch 74", periode=(1514, 1514), limite=10)
CRITERES = ["--titre", "Melencolia", "--artiste", "Dürer", "--reference", "Bartsch 74", "--periode", "1514", "--limite", "10"]


@pytest.mark.parametrize(("nom", "ids", "perdus"), [
    ("bnf", ["ark:/12148/cb42079031n", "ark:/12148/cb42058132m"], []),
    ("rijksmuseum", [], ["reference"]),
    ("met", ["336228", "360018", "363472", "391256"], ["reference"])])
def test_meme_demande_trois_reponses(nom, ids, perdus):
    r = ouvrir(nom, Rejeu(JOURNAL / nom)).chercher(DEMANDE)
    assert isinstance(r, Reponse) and r.total == len(ids)
    assert [x.id for x in r.resultats] == ids and [n.critere for n in r.non_traduits] == perdus


def test_seule_la_bnf_donne_un_titre_dans_sa_liste():
    assert ouvrir("bnf", Rejeu(JOURNAL / "bnf")).chercher(DEMANDE).resultats[0].titre.startswith("Melencolia I")


def test_commande_chercher(capsys):
    assert main(["chercher", *CRITERES, "--rejouer", str(JOURNAL)]) == 0
    s = capsys.readouterr().out
    assert s.count("INDEMANDABLE") == 2 and "https://catalogue.bnf.fr/api/SRU?" in s
    assert main(["chercher", "met", *CRITERES, "--rejouer", str(JOURNAL), "--json"]) == 0
    (r,) = json.loads(capsys.readouterr().out)
    assert r["issue"] == "reponse" and r["total"] == 4


def test_une_requete_absente_du_journal_ne_part_pas_sur_le_reseau(capsys):
    assert main(["chercher", "met", "--titre", "autre", "--rejouer", str(JOURNAL)]) == 2


def test_une_panne_se_voit_dans_le_code_de_sortie(tmp_path, capsys):
    d = tmp_path / "met"
    d.mkdir()
    e = json.loads((JOURNAL / "met" / "echanges.jsonl").read_text(encoding="utf-8"))
    (d / "echanges.jsonl").write_text(json.dumps(e | {"statut": 0, "corps": "coupure"}), encoding="utf-8")
    assert main(["chercher", "met", *CRITERES, "--rejouer", str(tmp_path)]) == 3
    s = capsys.readouterr().out
    assert "PANNE" in s and "résultat" not in s


@pytest.mark.parametrize("args", [["chercher"], ["chercher", "louvre", "--titre", "x"], ["chercher", "--periode", "XVIe", "--titre", "x"]])
def test_commandes_invalides(args, capsys):
    with pytest.raises(SystemExit):
        main(args)


def test_capacites(capsys):
    assert main(["capacites", "rijksmuseum"]) == 0
    assert "role       pas offert" in capsys.readouterr().out
