"""A4.2 - Keine Kontraktionen."""

from __future__ import annotations

import re

from aste.lib.findings import Finding
from aste.lib.text import line_col, strip_code
from aste.rules import load_rules

RULE_ID = "A4.2"
NAME = "Kontraktionen"


def check(text: str) -> list[Finding]:
    rules = load_rules()
    pattern = re.compile(rules.contraction_pattern)
    clean = strip_code(text)
    findings = []
    for match in pattern.finditer(clean):
        line, column = line_col(clean, match.start())
        findings.append(
            Finding(
                RULE_ID,
                rules.messages["contraction"].format(word=match.group(0)),
                line,
                column,
                "hinweis",
            )
        )
    return findings
