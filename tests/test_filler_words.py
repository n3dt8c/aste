from aste.checks.filler_words import check


def test_flags_filler():
    findings = check("Das ist eigentlich ganz einfach.")
    assert len(findings) == 1
    assert "eigentlich" in findings[0].message


def test_finds_capitalized_filler_at_sentence_start():
    assert len(check("Eigentlich ist das klar.")) == 1


def test_flags_gern():
    assert len(check("Ich mache das gern.")) == 1


def test_ignores_code():
    assert check("`eigentlich` ist ein Wort.") == []


def test_english_profile(monkeypatch):
    monkeypatch.setenv("ASTE_LANG", "en")
    assert len(check("This is actually clear.")) == 1
