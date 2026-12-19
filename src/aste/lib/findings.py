"""Befunde: Modell und Ausgabe als Text oder JSON."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from typing import Literal

from aste.rules import load_rules

Severity = Literal["fehler", "hinweis"]


@dataclass(frozen=True)
class Finding:
    """Ein einzelner Befund einer Prüfung."""

    rule_id: str
    message: str
    line: int
    column: int
    severity: Severity = "hinweis"


def _sorted(findings: list[Finding]) -> list[Finding]:
    return sorted(findings, key=lambda f: (f.line, f.column, f.rule_id))


def format_text(findings: list[Finding], source: str) -> str:
    messages = load_rules().messages
    if not findings:
        return messages["clean"]
    lines = [f"{source}:{f.line}:{f.column}  [{f.rule_id}]  {f.message}" for f in _sorted(findings)]
    count = (
        messages["count_one"]
        if len(findings) == 1
        else messages["count_many"].format(n=len(findings))
    )
    return "\n".join([*lines, count])


def format_json(findings: list[Finding], source: str) -> str:
    payload = {
        "source": source,
        "findings": [asdict(f) for f in _sorted(findings)],
        "summary": {"findings": len(findings)},
    }
    return json.dumps(payload, ensure_ascii=False, indent=2)
