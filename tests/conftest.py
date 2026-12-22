import pathlib
import socket
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).parent))


@pytest.fixture(autouse=True)
def hors_ligne(monkeypatch):
    """Aucun test ne touche le réseau."""

    def interdit(*a, **k):
        raise AssertionError("un test a voulu ouvrir une connexion")

    monkeypatch.setattr(socket.socket, "connect", interdit)
    monkeypatch.setattr(socket, "create_connection", interdit)
