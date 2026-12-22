"""Ce que chaque source fait vraiment d'un critère, constaté et daté. Rien ici ne vient de la documentation des API."""

from __future__ import annotations

import json
from importlib import resources

from .modele import CRITERES, Panne, Refus, ordre
from .sources import SOURCES
from .sources.base import Essai, Page, Source


def _verdict(essai: Essai, temoin: Page, variante: Page | Refus) -> str:
    if isinstance(variante, Refus):
        return "refusé"
    if essai.mots and temoin.total:
        if variante.total == 0:
            return "tous les mots sont exigés"
        return "un mot de plus élargit" if variante.total > temoin.total else "tous les mots ne sont pas exigés"
    if variante.total == temoin.total:
        return "sans effet visible" if temoin.total == 0 else "ignoré en silence"
    if variante.total == 0:
        return "filtre" if essai.critere else "aucun résultat, sans explication"
    return "filtre en partie" if essai.critere else "pris en compte"


def sonder(source: Source) -> dict:
    """Joue tous les essais de la source. Un essai en panne est dit indéterminé, jamais négatif."""
    vues: dict[str, tuple[Page | Refus | Panne, str]] = {}

    def total(params: dict[str, str]) -> tuple[Page | Refus | Panne, str]:
        url = source.url(source.paginer(params, 0, min(50, source.page_max)))
        if url not in vues:
            vues[url] = source.page(url)
        return vues[url]

    essais = []
    for x in source.essais:
        (t, _), (v, heure) = total(x.temoin), total(x.variante)
        if isinstance(t, Panne) or isinstance(v, Panne):
            verdict, detail = "indéterminé", (t if isinstance(t, Panne) else v).motif
        elif isinstance(t, Refus):
            verdict, detail = "témoin refusé", t.motif
        else:
            verdict, detail = _verdict(x, t, v), v.motif if isinstance(v, Refus) else ""
        essais.append({"essai": x.nom, "critere": x.critere, "verdict": verdict, "heure": heure,
                       "ordre": ordre([i for i, _ in t.resultats]) if x.critere and isinstance(t, Page) else None,
                       "temoin": {"params": x.temoin, "total": getattr(t, "total", None)},
                       "variante": {"params": x.variante, "total": getattr(v, "total", None)}, "detail": detail})
    return {"source": source.nom, "essais": essais, "page": _page(source)}


def _page(source: Source) -> dict:
    """La source rend-elle bien le nombre de résultats par page que l'adaptateur suppose ?"""
    large = next(x for x in source.essais if x.critere == "artiste").temoin
    p, heure = source.page(source.url(source.paginer(large, 0, source.page_max)))
    if not isinstance(p, Page):
        return {"verdict": "indéterminé", "heure": heure}
    attendu = min(source.page_max, p.total)
    return {"verdict": "conforme" if len(p.resultats) == attendu else "écart", "heure": heure, "demandes": attendu,
            "recus": len(p.resultats)}


def observation(nom: str) -> dict | None:
    """Dernière sonde livrée avec le paquet."""
    f = resources.files("portolan") / "observations" / f"{nom}.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.is_file() else None


def capacites(nom: str) -> dict:
    """Pour chaque critère : ce que la dernière sonde a constaté. Sans sonde, « non sondé » ; sans essai, « pas offert »."""
    source, obs = SOURCES[nom], observation(nom) or {}
    essais = obs.get("essais", [])
    offerts = {x.critere for x in source.essais}
    criteres = {c: {"verdict": "non sondé" if c in offerts else "pas offert", "ordre": None, "heure": None} for c in CRITERES}
    criteres |= {e["critere"]: {k: e[k] for k in ("verdict", "ordre", "heure")} for e in essais if e["critere"]}
    return {
        "source": nom,
        "libelle": source.libelle,
        "criteres": criteres,
        "pieges": [{k: e[k] for k in ("essai", "verdict", "heure")} for e in essais if not e["critere"]],
        "resultats_par_page": source.page_max,
        "portee": source.portee,
    }
