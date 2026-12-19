"""K6 - Keine Floskeln und Füllwörter."""

from __future__ import annotations

import re

from aste.data import FILLERS
from aste.lib.findings import Finding
from aste.lib.text import line_col, strip_code

RULE_ID = "K6"
NAME = "Füllwörter"
PATTERN = re.compile(
    r"\b(?:" + "|".join(re.escape(word) for word in FILLERS) + r")\b", re.IGNORECASE
)


def check(text: str) -> list[Finding]:
    clean = strip_code(text)
    findings = []
    for match in PATTERN.finditer(clean):
        line, column = line_col(clean, match.start())
        findings.append(
            Finding(RULE_ID, f"Füllwort '{match.group(0)}'. Streichen.", line, column, "hinweis")
        )
    return findings
