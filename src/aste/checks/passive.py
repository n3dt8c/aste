"""A3.6 - Mögliches Passiv erkennen."""

from __future__ import annotations

import re

from aste.lib.findings import Finding
from aste.lib.text import line_col, strip_code

RULE_ID = "A3.6"
NAME = "Passiv"
PATTERN = re.compile(r"\b(?:wird|werden|wurde|wurden)\s+(\w{6,}(?:t|en))\b", re.IGNORECASE)


def check(text: str) -> list[Finding]:
    clean = strip_code(text)
    findings = []
    for match in PATTERN.finditer(clean):
        line, column = line_col(clean, match.start())
        findings.append(
            Finding(RULE_ID, "Mögliches Passiv. Aktiv schreiben.", line, column, "hinweis")
        )
    return findings
