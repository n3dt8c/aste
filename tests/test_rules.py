import json

from aste.rules import load_rules


def test_loads_core_rules():
    rules = load_rules()
    assert len(rules.core_rules) == 10
    assert rules.core_rules[0] == "Ein Wort, eine Bedeutung."


def test_loads_check_data():
    rules = load_rules()
    assert rules.max_words == 20
    assert "eigentlich" in rules.fillers
    assert any(approved == "prüfen" for _, approved in rules.synonyms)


def test_loads_glossary():
    rules = load_rules()
    assert "prüfen" in rules.glossary


def test_env_override(tmp_path, monkeypatch):
    (tmp_path / "core.md").write_text("# Kern\n\n1. Nur ein Test.\n", encoding="utf-8")
    (tmp_path / "checks.json").write_text(
        json.dumps({"max_words": 5, "fillers": [], "vague_quantifiers": [], "synonyms": []}),
        encoding="utf-8",
    )
    (tmp_path / "glossary.json").write_text("{}", encoding="utf-8")
    monkeypatch.setenv("ASTE_RULES_DIR", str(tmp_path))
    rules = load_rules()
    assert rules.max_words == 5
    assert rules.core_rules == ["Nur ein Test."]
