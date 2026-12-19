from aste.checks.contractions import check


def test_flags_contraction():
    findings = check("Das gibt's nicht.")
    assert len(findings) == 1
    assert "gibt's" in findings[0].message


def test_ignores_quoted_word():
    assert check("Die 'Datei' heißt so.") == []


def test_ignores_code():
    assert check("Nutze `don't` im Code.") == []
