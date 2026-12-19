from aste.cli import main


def test_score_counts_passed_checks(tmp_path, capsys):
    path = tmp_path / "a.md"
    path.write_text("Das ist gut; das ist schlecht.", encoding="utf-8")
    assert main(["score", str(path)]) == 0
    assert "8 von 9 Prüfungen bestanden (89 %)" in capsys.readouterr().out


def test_rules_lists_checks(capsys):
    assert main(["rules"]) == 0
    out = capsys.readouterr().out
    assert "A8.1" in out
    assert "Semikolon" in out


def test_glossary_lists_all(capsys):
    main(["glossary"])
    assert "prüfen" in capsys.readouterr().out


def test_glossary_lookup(capsys):
    assert main(["glossary", "prüfen"]) == 0
    assert "korrekt" in capsys.readouterr().out


def test_glossary_unknown_word_exits_one(capsys):
    assert main(["glossary", "gibtsnicht"]) == 1


def test_rules_uses_profile_names(capsys, monkeypatch):
    monkeypatch.setenv("ASTE_LANG", "en")
    main(["rules"])
    assert "Semicolon" in capsys.readouterr().out
