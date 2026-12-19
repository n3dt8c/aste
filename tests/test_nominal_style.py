from aste.checks.nominal_style import check


def test_flags_nominalization():
    findings = check("Die Durchführung der Tests war lang.")
    assert len(findings) == 1
    assert "Durchführung" in findings[0].message


def test_whitelisted_word_is_accepted():
    assert check("Die Warnung war klar.") == []


def test_english_nominalization(monkeypatch):
    monkeypatch.setenv("ASTE_LANG", "en")
    assert len(check("The optimization runs.")) == 1
