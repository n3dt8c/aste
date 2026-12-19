"""A1.3 - Ein Wort, eine Bedeutung: Glossar-Synonyme melden."""

from __future__ import annotations

import re

from aste.lib.findings import Finding
from aste.lib.text import line_col, strip_code
from aste.rules import load_rules

RULE_ID = "A1.3"
NAME = "Glossar-Synonyme"


def check(text: str) -> list[Finding]:
    rules = load_rules()
    compiled = [
        (re.compile(pattern, re.IGNORECASE), approved) for pattern, approved in rules.synonyms
    ]
    clean = strip_code(text)
    findings = []
    for pattern, approved in compiled:
        for match in pattern.finditer(clean):
            line, column = line_col(clean, match.start())
            findings.append(
                Finding(
                    RULE_ID,
                    rules.messages["synonym"].format(word=match.group(0), approved=approved),
                    line,
                    column,
                    "hinweis",
                )
            )
    return findings
