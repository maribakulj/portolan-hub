"""Accès réseau : reprises, rythme par source, journal des réponses brutes et rejeu hors ligne."""

from __future__ import annotations

import http.client
import json
import pathlib
import time
import urllib.error
import urllib.request
from collections import defaultdict
from collections.abc import Callable
from dataclasses import asdict, dataclass

AGENT = "portolan/0.1"
A_REPRENDRE = {408, 425, 429, 500, 502, 503, 504}
BLOCAGES = {401, 403, 407}  # ni une réponse sur la collection, ni la peine d'insister


@dataclass(frozen=True)
class Echange:
    """Une requête et son issue. `statut` nul : aucune réponse HTTP, `corps` donne alors le motif."""

    url: str
    accept: str
    heure: str
    statut: int
    corps: str

    @property
    def en_panne(self) -> bool:
        return self.statut == 0 or self.statut in BLOCAGES | A_REPRENDRE

    @property
    def motif(self) -> str:
        return self.corps[:300] if self.statut == 0 else f"HTTP {self.statut} : {self.corps[:200]}"


class HorsJournal(LookupError):
    """En rejeu, la requête demandée n'a pas été enregistrée."""


class Direct:
    """Réseau, avec journal facultatif : chaque issue, panne comprise, est ajoutée à `echanges.jsonl`."""

    def __init__(self, journal: str | pathlib.Path | None = None, essais: int = 6, attente: float = 2.0,
                 dormir: Callable[[float], None] = time.sleep) -> None:
        self.essais, self.attente, self.dormir = essais, attente, dormir
        self._dernier: dict[str, float] = {}
        self._fichier = None
        if journal is not None:
            d = pathlib.Path(journal)
            d.mkdir(parents=True, exist_ok=True)
            self._fichier = d / "echanges.jsonl"

    def lire(self, url: str, accept: str = "*/*", intervalle: float = 0.2) -> Echange:
        hote = url.split("/")[2]
        for i in range(self.essais):
            reste = self._dernier.get(hote, float("-inf")) + intervalle - time.monotonic()
            if reste > 0:
                self.dormir(reste)
            e = self._un_essai(url, accept)
            self._dernier[hote] = time.monotonic()
            if e.statut != 0 and e.statut not in A_REPRENDRE:
                break
            if i < self.essais - 1:
                self.dormir(self.attente * (i + 1))
        if self._fichier:
            with self._fichier.open("a", encoding="utf-8") as f:
                f.write(json.dumps(asdict(e), ensure_ascii=False) + "\n")
        return e

    @staticmethod
    def _un_essai(url: str, accept: str) -> Echange:
        heure = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        try:
            r = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": accept})
            with urllib.request.urlopen(r, timeout=60) as rep:
                return Echange(url, accept, heure, rep.status, rep.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            try:
                corps = e.read().decode("utf-8", "replace")
            except (OSError, http.client.HTTPException):
                corps = ""
            return Echange(url, accept, heure, e.code, corps)
        except (OSError, http.client.HTTPException, UnicodeDecodeError) as e:
            return Echange(url, accept, heure, 0, f"{type(e).__name__} : {e}")


class Rejeu:
    """Rend les réponses d'un journal, dans l'ordre où chaque requête a été faite. N'ouvre aucune connexion."""

    def __init__(self, journal: str | pathlib.Path) -> None:
        self._file: dict[tuple[str, str], list[Echange]] = defaultdict(list)
        with (pathlib.Path(journal) / "echanges.jsonl").open(encoding="utf-8") as f:
            for ligne in f:
                e = Echange(**json.loads(ligne))
                self._file[e.url, e.accept].append(e)

    def lire(self, url: str, accept: str = "*/*", intervalle: float = 0.0) -> Echange:
        suite = self._file.get((url, accept))
        if not suite:
            raise HorsJournal(url)
        return suite.pop(0) if len(suite) > 1 else suite[0]
