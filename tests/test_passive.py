from aste.checks.passive import check


def test_flags_passive():
    assert len(check("Das wird geprüft.")) == 1


def test_ignores_short_adjective():
    assert check("Der Tag wird gut.") == []


def test_flags_werden_getestet():
    assert len(check("Die Regeln werden getestet.")) == 1


def test_english_passive(monkeypatch):
    monkeypatch.setenv("ASTE_LANG", "en")
    assert len(check("The file is created.")) == 1
