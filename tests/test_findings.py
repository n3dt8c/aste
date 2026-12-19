import json

from aste.lib.findings import Finding, format_json, format_text


def test_format_text_single_finding():
    finding = Finding(rule_id="A8.1", message="Kein Semikolon.", line=3, column=12, severity="fehler")
    assert format_text([finding], "demo.md") == (
        "demo.md:3:12  [A8.1]  Kein Semikolon.\n1 Befund."
    )


def test_format_text_empty():
    assert format_text([], "demo.md") == "Keine Befunde. Alle Prüfungen bestanden."


def test_format_text_sorts_by_position():
    later = Finding(rule_id="K6", message="b", line=2, column=1)
    earlier = Finding(rule_id="A8.1", message="a", line=1, column=5)
    output = format_text([later, earlier], "x.md")
    assert output.splitlines()[0].startswith("x.md:1:5")


def test_format_json_is_machine_readable():
    data = json.loads(format_json([Finding("A8.1", "x", 1, 2)], "a.md"))
    assert data["source"] == "a.md"
    assert data["findings"][0]["rule_id"] == "A8.1"
    assert data["summary"]["findings"] == 1


def test_format_json_keeps_umlauts():
    data = json.loads(format_json([Finding("K6", "Füllwort 'eigentlich'.", 1, 1)], "a.md"))
    assert "Füllwort" in data["findings"][0]["message"]
