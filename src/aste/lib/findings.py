"""Befunde: Modell und Ausgabe als Text oder JSON."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from typing import Literal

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
    if not findings:
        return "Keine Befunde. Alle Prüfungen bestanden."
    lines = [f"{source}:{f.line}:{f.column}  [{f.rule_id}]  {f.message}" for f in _sorted(findings)]
    count = "1 Befund." if len(findings) == 1 else f"{len(findings)} Befunde."
    return "\n".join([*lines, count])


def format_json(findings: list[Finding], source: str) -> str:
    payload = {
        "source": source,
        "findings": [asdict(f) for f in _sorted(findings)],
        "summary": {"findings": len(findings)},
    }
    return json.dumps(payload, ensure_ascii=False, indent=2)
