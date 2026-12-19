import pytest


@pytest.fixture(autouse=True)
def german_profile(monkeypatch):
    """Die meisten Tests prüfen deutsche Texte mit dem deutschen Profil."""
    monkeypatch.setenv("ASTE_LANG", "de")
