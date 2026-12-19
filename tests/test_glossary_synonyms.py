from aste.checks.glossary_synonyms import check


def test_flags_synonym():
    findings = check("Ich checke die Datei.")
    assert len(findings) == 1
    assert "prüfen" in findings[0].message


def test_ignores_noun_anlage():
    assert check("Die Anlage ist groß.") == []
