"""A3.6 - Mögliches Passiv erkennen."""

from __future__ import annotations

import re

from aste.lib.findings import Finding
from aste.lib.text import line_col, strip_code
from aste.rules import load_rules

RULE_ID = "A3.6"
NAME = "Passiv"


def check(text: str) -> list[Finding]:
    rules = load_rules()
    aux = "|".join(re.escape(word) for word in rules.passive_auxiliaries)
    pattern = re.compile(rf"\b(?:{aux})\s+({rules.passive_participle})\b", re.IGNORECASE)
    clean = strip_code(text)
    findings = []
    for match in pattern.finditer(clean):
        line, column = line_col(clean, match.start())
        findings.append(Finding(RULE_ID, rules.messages["passive"], line, column, "hinweis"))
    return findings
