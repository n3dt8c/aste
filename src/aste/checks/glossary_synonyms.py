"""A1.3 - Ein Wort, eine Bedeutung: Glossar-Synonyme melden."""

from __future__ import annotations

import re

from aste.lib.findings import Finding
from aste.lib.text import line_col, strip_code
from aste.rules import load_rules

RULE_ID = "A1.3"
NAME = "Glossar-Synonyme"


def check(text: str) -> list[Finding]:
    synonyms = load_rules().synonyms
    compiled = [(re.compile(pattern, re.IGNORECASE), approved) for pattern, approved in synonyms]
    clean = strip_code(text)
    findings = []
    for pattern, approved in compiled:
        for match in pattern.finditer(clean):
            line, column = line_col(clean, match.start())
            findings.append(
                Finding(
                    RULE_ID,
                    f"Synonym: '{match.group(0)}' → '{approved}'.",
                    line,
                    column,
                    "hinweis",
                )
            )
    return findings
