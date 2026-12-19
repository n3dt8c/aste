"""K6 - Keine Floskeln und Füllwörter."""

from __future__ import annotations

import re

from aste.lib.findings import Finding
from aste.lib.text import line_col, strip_code
from aste.rules import load_rules

RULE_ID = "K6"
NAME = "Füllwörter"


def check(text: str) -> list[Finding]:
    rules = load_rules()
    pattern = re.compile(
        r"\b(?:" + "|".join(re.escape(word) for word in rules.fillers) + r")\b", re.IGNORECASE
    )
    clean = strip_code(text)
    findings = []
    for match in pattern.finditer(clean):
        line, column = line_col(clean, match.start())
        findings.append(
            Finding(
                RULE_ID, rules.messages["filler"].format(word=match.group(0)), line, column, "hinweis"
            )
        )
    return findings
