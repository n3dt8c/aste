"""K9 - Vage Mengenangaben durch Zahlen ersetzen."""

from __future__ import annotations

import re

from aste.data import VAGUE_QUANTIFIERS
from aste.lib.findings import Finding
from aste.lib.text import line_col, strip_code

RULE_ID = "K9"
NAME = "Vage Mengen"
PATTERN = re.compile(
    r"\b(?:" + "|".join(re.escape(word) for word in VAGUE_QUANTIFIERS) + r")\b", re.IGNORECASE
)


def check(text: str) -> list[Finding]:
    clean = strip_code(text)
    findings = []
    for match in PATTERN.finditer(clean):
        before = clean[max(0, match.start() - 4) : match.start()].lower()
        if before.rstrip().endswith("wie"):
            continue
        line, column = line_col(clean, match.start())
        findings.append(
            Finding(
                RULE_ID, f"Vage Menge: '{match.group(0)}'. Zahl nennen.", line, column, "hinweis"
            )
        )
    return findings
