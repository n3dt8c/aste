"""A8.1 - Kein Semikolon."""

from __future__ import annotations

import re

from aste.lib.findings import Finding
from aste.lib.text import line_col, strip_code
from aste.rules import load_rules

RULE_ID = "A8.1"
NAME = "Semikolon"


def check(text: str) -> list[Finding]:
    message = load_rules().messages["semicolon"]
    clean = strip_code(text)
    findings = []
    for match in re.finditer(";", clean):
        line, column = line_col(clean, match.start())
        findings.append(Finding(RULE_ID, message, line, column, "fehler"))
    return findings
