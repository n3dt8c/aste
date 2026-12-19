"""A3.4 - Keine Hilfsverb-Ketten."""

from __future__ import annotations

import re

from aste.lib.findings import Finding
from aste.lib.text import line_col, strip_code
from aste.rules import load_rules

RULE_ID = "A3.4"
NAME = "Hilfsverb-Ketten"


def check(text: str) -> list[Finding]:
    rules = load_rules()
    pattern = re.compile(rf"\b{rules.aux1}\b[^.!?\n]{{0,60}}\b{rules.aux2}\b", re.IGNORECASE)
    clean = strip_code(text)
    findings = []
    for match in pattern.finditer(clean):
        line, column = line_col(clean, match.start())
        findings.append(Finding(RULE_ID, rules.messages["aux_chain"], line, column, "hinweis"))
    return findings
