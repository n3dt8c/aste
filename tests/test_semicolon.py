from aste.checks import run_checks
from aste.checks.semicolon import check


def test_flags_semicolon():
    findings = check("Er lief; sie ging.")
    assert len(findings) == 1
    assert findings[0].rule_id == "A8.1"
    assert findings[0].severity == "fehler"
    assert findings[0].line == 1
    assert findings[0].column == 8


def test_ignores_semicolon_in_inline_code():
    assert check("Nutze `a; b`.") == []


def test_ignores_semicolon_in_fenced_block():
    assert check("```js\nlet a; let b;\n```") == []


def test_fenced_block_keeps_line_numbers():
    findings = check("```\na; b;\n```\nC; D")
    assert len(findings) == 1
    assert findings[0].line == 4


def test_run_checks_sorts_by_position():
    findings = run_checks("A; B; C")
    assert [f.column for f in findings] == [2, 5]


def test_message_follows_profile(monkeypatch):
    monkeypatch.setenv("ASTE_LANG", "en")
    findings = check("A; B")
    assert findings
    assert "Avoid the semicolon" in findings[0].message
