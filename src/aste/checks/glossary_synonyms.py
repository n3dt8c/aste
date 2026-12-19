"""A1.3 - Ein Wort, eine Bedeutung: Glossar-Synonyme melden."""

from __future__ import annotations

import re

from aste.data import SYNONYM_PATTERNS
from aste.lib.findings import Finding
from aste.lib.text import line_col, strip_code

RULE_ID = "A1.3"
NAME = "Glossar-Synonyme"
COMPILED = [(re.compile(pattern, re.IGNORECASE), approved) for pattern, approved in SYNONYM_PATTERNS]


def check(text: str) -> list[Finding]:
    clean = strip_code(text)
    findings = []
    for pattern, approved in COMPILED:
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
