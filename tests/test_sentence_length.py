from aste.checks.sentence_length import check


def test_flags_long_sentence():
    findings = check(" ".join(["Wort"] * 21) + ".")
    assert len(findings) == 1
    assert findings[0].rule_id == "A5.1"


def test_accepts_20_words():
    assert check(" ".join(["Wort"] * 20) + ".") == []


def test_ignores_code():
    assert check("```\n" + " ".join(["x"] * 30) + "\n```") == []
