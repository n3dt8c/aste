"""K9 - Vage Mengenangaben durch Zahlen ersetzen."""

from __future__ import annotations

import re

from aste.lib.findings import Finding
from aste.lib.text import line_col, strip_code
from aste.rules import load_rules

RULE_ID = "K9"
NAME = "Vage Mengen"


def check(text: str) -> list[Finding]:
    vague = load_rules().vague_quantifiers
    pattern = re.compile(r"\b(?:" + "|".join(re.escape(word) for word in vague) + r")\b", re.IGNORECASE)
    clean = strip_code(text)
    findings = []
    for match in pattern.finditer(clean):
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
