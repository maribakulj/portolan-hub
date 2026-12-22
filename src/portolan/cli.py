"""portolan sonder | capacites | chercher | notice"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict

from . import SOURCES, Demande, Direct, HorsJournal, Indemandable, Panne, Refus, Rejeu, Reponse, capacites, sonder
from .sources.base import Source

PANNE, REFUS = 3, 4  # codes de sortie : un script ne doit pas confondre une panne et une liste vide


def _annees(s: str) -> tuple[int, int]:
    a, _, b = s.partition("-")
    try:
        return int(a), int(b or a)
    except ValueError:
        raise argparse.ArgumentTypeError("attendu : 1514 ou 1500-1520") from None


def _analyseur() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="portolan", description="Poser la même demande à plusieurs collections patrimoniales.")
    sous = p.add_subparsers(dest="commande", required=True)
    noms = sorted(SOURCES)

    def commande(nom: str, aide: str) -> argparse.ArgumentParser:
        c = sous.add_parser(nom, help=aide, description=aide)
        c.add_argument("--json", action="store_true", help="sortie JSON")
        return c

    def reseau(c: argparse.ArgumentParser) -> None:
        g = c.add_mutually_exclusive_group()
        g.add_argument("--journal", metavar="DOSSIER", help="enregistrer les réponses brutes")
        g.add_argument("--rejouer", metavar="DOSSIER", help="relire un journal, sans réseau")

    c = commande("sonder", "Constater ce que chaque source fait des critères.")
    c.add_argument("sources", nargs="*", metavar="SOURCE", help=", ".join(noms))
    c.add_argument("--vers", metavar="DOSSIER", help="écrire une observation par source")
    reseau(c)
    c = commande("capacites", "Afficher la dernière observation livrée.")
    c.add_argument("source", choices=noms)
    c = commande("chercher", "Poser une demande.")
    c.add_argument("sources", nargs="*", metavar="SOURCE", help="toutes par défaut")
    for o in ("texte", "titre", "artiste", "sujet", "role", "type", "reference"):
        c.add_argument(f"--{o}")
    c.add_argument("--periode", type=_annees, metavar="1500-1520")
    c.add_argument("--limite", type=int, default=50)
    reseau(c)
    c = commande("notice", "Relire une notice telle que la source la donne.")
    c.add_argument("source", choices=noms)
    c.add_argument("id")
    reseau(c)
    return p


def _dire(nom: str, r: Reponse | Indemandable | Refus | Panne) -> None:
    print(f"\n{SOURCES[nom].libelle}")
    if isinstance(r, Panne):
        print(f"  PANNE, on ne sait rien : {r.motif}")
    elif isinstance(r, Refus):
        print(f"  REFUS de la source : {r.motif}")
    if isinstance(r, Reponse):
        print(f"  {r.total} résultat(s), {len(r.resultats)} reçu(s) ; {r.sens_du_total}")
        for t in r.traduits:
            print(f"  {t.critere} → {t.champ}" + ("" if t.dedie else " (champ voisin)") + (f" ; {t.note}" if t.note else ""))
    if isinstance(r, Reponse | Indemandable):
        for n in r.non_traduits:
            print(f"  {n.critere} INDEMANDABLE : {n.raison}")
    if isinstance(r, Indemandable):
        print("  rien n'a été envoyé")
    if isinstance(r, Reponse):
        for a in r.alertes:
            print(f"  attention : {a}")
        if r.ordre == "par identifiant":
            print("  attention : résultats rangés par identifiant, le rang ne mesure rien")
        for x in r.resultats[:10]:
            print(f"  {x.rang:4}  {x.id}  {x.titre or ''}")
        print("  " + r.urls[0])


def _sonder_et_ecrire(source: Source, vers: str | None) -> dict:
    """Chaque observation est écrite dès qu'elle est prête : une source lente ne retient pas les autres."""
    o = sonder(source)
    if vers:
        d = pathlib.Path(vers)
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{source.nom}.json").write_text(json.dumps(o, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return o


def main(argv: list[str] | None = None) -> int:
    analyseur = _analyseur()
    a = analyseur.parse_args(argv)
    if a.commande == "capacites":
        c = capacites(a.source)
        if a.json:
            print(json.dumps(c, ensure_ascii=False, indent=1))
        else:
            print(c["libelle"])
            for k, v in c["criteres"].items():
                print(f"  {k:10} {v['verdict']}" + (f", ordre {v['ordre']}  ({v['heure']})" if v["heure"] else ""))
            for x in c["pieges"]:
                print(f"  {x['essai']} : {x['verdict']}")
        return 0

    if getattr(a, "sources", None) is not None:
        inconnues = set(a.sources) - set(SOURCES)
        if inconnues:
            analyseur.error(f"source inconnue : {', '.join(sorted(inconnues))}")
    noms = [a.source] if a.commande == "notice" else list(dict.fromkeys(a.sources)) or list(SOURCES)

    def transport(nom: str) -> Direct | Rejeu:  # un journal par source : elles sont interrogées en parallèle
        if a.rejouer:
            return Rejeu(pathlib.Path(a.rejouer) / nom)
        return Direct(pathlib.Path(a.journal) / nom if a.journal else None)

    if a.commande == "chercher":
        try:
            d = Demande(a.texte, a.titre, a.artiste, a.sujet, a.role, a.periode, a.type, a.reference, a.limite)
        except ValueError as x:
            analyseur.error(str(x))
    try:
        if a.commande == "notice":
            res = [SOURCES[a.source](transport(a.source)).notice(a.id)]
        else:
            def tache(n: str):
                s = SOURCES[n](transport(n))
                return s.chercher(d) if a.commande == "chercher" else _sonder_et_ecrire(s, a.vers)

            with ThreadPoolExecutor(len(noms)) as ex:
                res = list(ex.map(tache, noms))
    except (HorsJournal, FileNotFoundError) as x:
        print(f"absent du journal : {x}", file=sys.stderr)
        return 2

    if a.commande == "sonder":
        if a.json:
            print(json.dumps(res, ensure_ascii=False, indent=1))
        else:
            for r in res:
                print(f"\n{SOURCES[r['source']].libelle}")
                for e in r["essais"]:
                    totaux = f"{e['temoin']['total']} → {e['variante']['total']}"
                    print(f"  {e['essai']:34} {e['verdict']:32} {totaux}  {e['detail'][:70] or e['ordre'] or ''}")
                print(f"  {'taille de page':34} {r['page']['verdict']}")
        verdicts = [v for r in res for v in (r["page"]["verdict"], *(e["verdict"] for e in r["essais"]))]
        return PANNE if "indéterminé" in verdicts else 0

    if a.json:
        print(json.dumps([{"issue": type(r).__name__.lower(), **asdict(r)} for r in res], ensure_ascii=False, indent=1))
    elif a.commande == "notice" and not isinstance(res[0], Refus | Panne):
        print(res[0].brut)
    else:
        for n, r in zip(noms, res, strict=True):
            _dire(n, r)
    return PANNE if any(isinstance(r, Panne) for r in res) else REFUS if any(isinstance(r, Refus) for r in res) else 0
