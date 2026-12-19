"""A3.4 - Keine Hilfsverb-Ketten."""

from __future__ import annotations

import re

from aste.lib.findings import Finding
from aste.lib.text import line_col, strip_code

RULE_ID = "A3.4"
NAME = "Hilfsverb-Ketten"

AUX1 = (
    r"(?:habe|haben|hat|hatte|hätte|wird|werden|wurde|wurden|würde|kann|können"
    r"|könnte|muss|müssen|müsste|soll|sollen|sollte|darf|dürfen|will|wollen)"
)
AUX2 = r"(?:werden|worden|können|müssen|sollen|haben|sein|würde|könnte|hätte)"
PATTERN = re.compile(rf"\b{AUX1}\b[^.!?\n]{{0,60}}\b{AUX2}\b", re.IGNORECASE)


def check(text: str) -> list[Finding]:
    clean = strip_code(text)
    findings = []
    for match in PATTERN.finditer(clean):
        line, column = line_col(clean, match.start())
        findings.append(
            Finding(RULE_ID, "Hilfsverb-Kette. Einen einfachen Satz schreiben.", line, column, "hinweis")
        )
    return findings
