"""A1.13 - Kein Nominalstil."""

from __future__ import annotations

import re

from aste.lib.findings import Finding
from aste.lib.text import line_col, strip_code

RULE_ID = "A1.13"
NAME = "Nominalstil"
WORD = re.compile(r"\b[A-ZÄÖÜ][a-zäöüß]*(?:ung|nahme)\b")
WHITELIST = {"Warnung", "Meinung", "Wohnung", "Zeitung", "Ordnung", "Bedingung", "Umgebung"}


def check(text: str) -> list[Finding]:
    clean = strip_code(text)
    findings = []
    for match in WORD.finditer(clean):
        word = match.group(0)
        if word in WHITELIST:
            continue
        line, column = line_col(clean, match.start())
        findings.append(
            Finding(RULE_ID, f"Nominalstil: '{word}'. Verb verwenden.", line, column, "hinweis")
        )
    return findings
