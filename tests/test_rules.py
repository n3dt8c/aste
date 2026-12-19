import shutil
from pathlib import Path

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


def test_loads_messages_and_demo():
    rules = load_rules()
    assert "Befund" in rules.messages["count_one"]
    assert "ASTE-Demo" in rules.demo


def test_default_language_is_english(monkeypatch):
    monkeypatch.delenv("ASTE_LANG", raising=False)
    rules = load_rules()
    assert rules.language == "en"
    assert rules.core_rules[0] == "One word, one meaning."


def test_env_selects_language(monkeypatch):
    monkeypatch.setenv("ASTE_LANG", "en")
    assert load_rules().language == "en"


def test_env_override_rules_root(tmp_path, monkeypatch):
    source = Path(__file__).resolve().parents[1] / "rules" / "de"
    shutil.copytree(source, tmp_path / "xx")
    (tmp_path / "xx" / "core.md").write_text("1. Nur ein Test.\n", encoding="utf-8")
    monkeypatch.setenv("ASTE_RULES_DIR", str(tmp_path))
    monkeypatch.setenv("ASTE_LANG", "xx")
    assert load_rules().core_rules == ["Nur ein Test."]
